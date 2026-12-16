import React, { useEffect } from 'react';
import { DashboardCore } from '@splunk/dashboard-core';
import { DashboardContextProvider } from '@splunk/dashboard-context';
import EnterpriseViewOnlyPreset from '@splunk/dashboard-presets/EnterpriseViewOnlyPreset';
import Button from '@splunk/react-ui/Button';
import variables from '@splunk/themes/variables';
import styled from 'styled-components';
import SearchJob from '@splunk/search-job';
import type { DashboardCoreApi } from '@splunk/dashboard-types';

import { getActionButtons, waitForElementToDisplayAndMoveThemToCanvas } from './utils';
import { OPEN_SEARCH_LABEL } from './ErrorPageConfig';
import { getUnifiedConfigs } from '../../util/util';
import { FEATURE_FLAGS } from './consts';

const OpenSearchStyledBtn = styled(Button)`
    max-width: fit-content;
    font-size: ${variables.fontSize};
    align-content: flex-end;
    place-self: end;
    grid-column: 2;
    grid-row: 4;
    bottom: 8px;
`;

const ERROR_COUNT_QUERY_SUFFIX = /\|\s*timechart\s+count\s+as\s+Errors\s+by\s+exc_l\s*$/i;

const escapeSplunkSearchValue = (value: string) =>
    `"${value
        .replace(/\\/g, '\\\\')
        .replace(/"/g, '\\"')
        .replace(/\r/g, '\\r')
        .replace(/\n/g, '\\n')
        .replace(/\t/g, '\\t')}"`;

// const OpenTroubleshootingBtn = styled(OpenSearchStyledBtn)` // commented out for now but will be needed latter on
//     margin-right: 145px;
// `;

export const ErrorDashboard = ({
    dashboardDefinition,
}: {
    dashboardDefinition: Record<string, unknown>;
}) => {
    // const [displayTroubleShootingModal, setDisplayTroubleShootingModal] = useState(false); // commented out for now but will be needed latter on
    const dashboardCoreApi = React.useRef<DashboardCoreApi | null>();
    const globalConfig = getUnifiedConfigs();

    const setDashboardCoreApi = React.useCallback((api: DashboardCoreApi | null) => {
        dashboardCoreApi.current = api;
    }, []);

    useEffect(() => {
        waitForElementToDisplayAndMoveThemToCanvas(
            '[data-input-id="errors_tab_input"][data-input-type="input.timerange"]',
            '#errors_tab_description_viz'
        );

        waitForElementToDisplayAndMoveThemToCanvas(
            '[data-input-id="errors_type_input"][data-input-type="input.multiselect"]',
            '#errors_tab_errors_list_viz'
        );

        waitForElementToDisplayAndMoveThemToCanvas(
            '#open_search_error_events_tab_with_types',
            '#errors_tab_errors_list_viz'
        );
        // waitForElementToDisplayAndMoveThemToCanvas( // commented out for now but will be needed latter on
        //     '#open_trouble_shooting_overlay',
        //     '#errors_tab_errors_list_viz'
        // );
    }, []);

    useEffect(() => {
        // dashboardCoreApi?.current at beginning is null so ignore that iteration
        if (!dashboardCoreApi?.current) {
            return () => {};
        }

        const dataSources = dashboardDefinition.dataSources as
            | {
                  errors_tab_errors_count_ds?: {
                      options?: { query?: unknown };
                  };
              }
            | undefined;
        const errorCountQuery = dataSources?.errors_tab_errors_count_ds?.options?.query;

        if (typeof errorCountQuery !== 'string') {
            return () => {};
        }

        const errorTypesQuery = errorCountQuery.replace(
            ERROR_COUNT_QUERY_SUFFIX,
            '| stats count by exc_l'
        );

        if (errorTypesQuery === errorCountQuery) {
            return () => {};
        }

        // Derive options from the generated query so the dropdown uses the same
        // add-on source, log levels, and fallback category as the error panels.
        const mySearchJob = SearchJob.create(
            {
                search: errorTypesQuery,
                earliest_time: '-7d',
                latest_time: 'now',
            },
            { cache: true, cancelOnUnload: true } // default cache 10min = 600 in seconds
        );

        const resultsSubscription = mySearchJob
            .getResults()
            .subscribe((results: { results?: Array<{ exc_l: string }> }) => {
                if (results?.results?.length) {
                    const copyJson = JSON.parse(JSON.stringify(dashboardDefinition));
                    const items = copyJson.inputs.errors_type_input.options
                        .items as Array<{ label: string; value: string }>;
                    const existingValues = new Set(items.map((item) => item.value));
                    results.results
                        .filter(
                            (result) =>
                                typeof result.exc_l === 'string' && result.exc_l.length > 0
                        )
                        .sort((a, b) => {
                            const nameA = a.exc_l.toUpperCase(); // ignore upper and lowercase
                            const nameB = b.exc_l.toUpperCase(); // ignore upper and lowercase
                            if (nameA < nameB) {
                                return -1;
                            }
                            if (nameA > nameB) {
                                return 1;
                            }

                            // names must be equal
                            return 0;
                        })
                        .forEach((result) => {
                            const value = escapeSplunkSearchValue(result.exc_l);
                            if (!existingValues.has(value)) {
                                items.push({ label: result.exc_l, value });
                                existingValues.add(value);
                            }
                        });

                    dashboardCoreApi.current?.updateDefinition(copyJson);
                }
            });

        return () => {
            resultsSubscription.unsubscribe();
        };
    }, [dashboardDefinition, dashboardCoreApi]);

    return dashboardDefinition ? (
        <DashboardContextProvider
            preset={EnterpriseViewOnlyPreset}
            initialDefinition={dashboardDefinition}
            featureFlags={FEATURE_FLAGS}
        >
            <>
                <OpenSearchStyledBtn
                    id="open_search_error_events_tab_with_types"
                    label={OPEN_SEARCH_LABEL}
                    openInNewContext
                    onClick={
                        () =>
                            (
                                document.querySelector(
                                    '#errors_tab_errors_list_viz [data-test="open-search-button"]'
                                ) as HTMLElement
                            )?.click() // todo: no better easy way to get events table query
                    }
                />
                {/* <OpenTroubleshootingBtn // commented out for now but will be needed latter on
                    id="open_trouble_shooting_overlay"
                    label={TROUBLESHOOTING_BTN_LABEL}
                    onClick={() => setDisplayTroubleShootingModal(true)}
                    icon={<QuestionCircle width={16} height={16} />}
                /> */}
                {/* <DashboardInfoModal  // commented out for now but will be needed latter on
                    title={TROUBLESHOOTING_CONFIG.TITLE}
                    subtitle={TROUBLESHOOTING_CONFIG.DESCRIPTION}
                    open={displayTroubleShootingModal}
                    handleRequestClose={() => setDisplayTroubleShootingModal(false)}
                    closeBtnLabel={TROUBLESHOOTING_CONFIG.CLOSE_LABEL}
                    infoMessage={TROUBLESHOOTING_CONFIG.INFO_MESSAGE}
                    listIntroductionText={TROUBLESHOOTING_CONFIG.LIST_INTRODUCTION_TEXT}
                    errorTypesInfo={TROUBLESHOOTING_CONFIG.BASIC_ERROR_TYPES}
                    troubleshootingButton={{
                        link: globalConfig.pages.dashboard?.troubleshooting_url,
                    }}
                /> */}
                <DashboardCore
                    width="100%"
                    height="auto"
                    actionMenus={getActionButtons('error')}
                    dashboardCoreApiRef={setDashboardCoreApi}
                />
            </>
        </DashboardContextProvider>
    ) : null;
};

export default ErrorDashboard;
