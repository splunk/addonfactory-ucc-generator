import{r as m,j as p,h as d,H as u,m as f}from"./iframe-CuepS9Sg.js";import{S as n}from"./ControlWrapper-C2sAYNt0.js";import{s as b}from"./util-B0NGkE0B.js";import{g}from"./globalConfigMock-DSzerkQc.js";import{w as v}from"./withControlGroup-WUUjjolO.js";import"./preload-helper-BWMXw09x.js";import"./Date-DK-zlGUn.js";import"./ChevronLeft-DFuRsOLp.js";import"./ChevronRight-B9j7K6Ly.js";import"./ExclamationTriangle-_lQTTIM7.js";import"./Box-jPLwCQmC.js";import"./MarkdownMessage-7M0F9xuU.js";import"./Link-BkiviJEK.js";import"./Divider-B_A0QAmV.js";import"./CollapsiblePanel-5-_ggaMH.js";import"./SVGInternal-CF8gfpMi.js";import"./Number-NF4_tV7b.js";import"./Menu-Bwoe4yaP.js";import"./Heading-CwOAUmTD.js";import"./_baseDifference-CjOu7kMN.js";import"./script-CaEx-9oo.js";import"./url-DlyuaHNv.js";import"./url-Aph8iRKR.js";import"./messageUtil-DLEGnvWF.js";import"./textUtils-B38nSWCN.js";import"./api-LbmDgDH6.js";import"./DatePickerComponent-BqFUulZZ.js";import"./Group-CxbG2YOq.js";const{fn:h}=__STORYBOOK_MODULE_TEST__,J={component:n,title:"SingleInputComponent",parameters:{msw:{handlers:[d.get("/servicesNS/nobody/-/*",()=>u.json(f))]}},render:a=>{const[l,i]=m.useState(a.value);return b(g()),p.jsx(n,{...a,handleChange:(c,s)=>{typeof s=="string"&&i(s),a.handleChange(c,s)},value:l})},decorators:[v]},r={handleChange:h(),disabled:!1,error:!1,field:"field",value:"",dependencyValues:void 0,controlOptions:{autoCompleteFields:[{label:"aaa",value:"aaa"},{label:"bbb",value:"bbb"},{label:"ccc",value:"ccc"},{label:"ddd",value:"ddd"},{label:"test",value:"test"},{label:"test1",value:"test1"},{label:"test2",value:"test2"},{label:"test3",value:"test3"},{label:"test4",value:"test4"},{label:"test5",value:"test5"}],endpointUrl:void 0,denyList:"denyList",allowList:"allowList",dependencies:void 0,createSearchChoice:!0,referenceName:void 0,disableSearch:!0,labelField:"labelField",hideClearBtn:!1},required:!1},e={args:r},t={args:{...r,controlOptions:{createSearchChoice:!0}}},o={args:{...r,controlOptions:{...r.controlOptions,allowList:"test1",denyList:"test1",referenceName:"refernceName"}}};e.parameters={...e.parameters,docs:{...e.parameters?.docs,source:{originalSource:`{
  args: common
}`,...e.parameters?.docs?.source}}};t.parameters={...t.parameters,docs:{...t.parameters?.docs,source:{originalSource:`{
  args: {
    ...common,
    controlOptions: {
      createSearchChoice: true
    }
  }
}`,...t.parameters?.docs?.source}}};o.parameters={...o.parameters,docs:{...o.parameters?.docs,source:{originalSource:`{
  args: {
    ...common,
    controlOptions: {
      ...common.controlOptions,
      allowList: 'test1',
      denyList: 'test1',
      referenceName: 'refernceName'
    }
  }
}`,...o.parameters?.docs?.source}}};const P=["SelectList","AcceptAnyInput","AllowDenyListFromBackend"];export{t as AcceptAnyInput,o as AllowDenyListFromBackend,e as SelectList,P as __namedExportsOrder,J as default};
