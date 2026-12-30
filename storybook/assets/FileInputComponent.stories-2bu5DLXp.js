import{F as o}from"./ControlWrapper-C2sAYNt0.js";import{w as s}from"./withControlGroup-WUUjjolO.js";import"./iframe-CuepS9Sg.js";import"./preload-helper-BWMXw09x.js";import"./Date-DK-zlGUn.js";import"./ChevronLeft-DFuRsOLp.js";import"./ChevronRight-B9j7K6Ly.js";import"./ExclamationTriangle-_lQTTIM7.js";import"./Box-jPLwCQmC.js";import"./MarkdownMessage-7M0F9xuU.js";import"./Link-BkiviJEK.js";import"./Divider-B_A0QAmV.js";import"./CollapsiblePanel-5-_ggaMH.js";import"./SVGInternal-CF8gfpMi.js";import"./Number-NF4_tV7b.js";import"./Menu-Bwoe4yaP.js";import"./Heading-CwOAUmTD.js";import"./_baseDifference-CjOu7kMN.js";import"./script-CaEx-9oo.js";import"./url-DlyuaHNv.js";import"./url-Aph8iRKR.js";import"./util-B0NGkE0B.js";import"./messageUtil-DLEGnvWF.js";import"./textUtils-B38nSWCN.js";import"./api-LbmDgDH6.js";import"./DatePickerComponent-BqFUulZZ.js";import"./Group-CxbG2YOq.js";const{fn:a}=__STORYBOOK_MODULE_TEST__,b={component:o,title:"FileInputComponent",parameters:{snapshots:{height:300}},decorators:[s]},e={args:{handleChange:a(),field:"fileInptuComponent",controlOptions:{fileSupportMessage:"test support message",supportedFileTypes:["json","txt"],maxFileSize:500},disabled:!1}},t={args:{...e.args,fileNameToDisplay:"Test_file_name.json"}},r={args:{...e.args,fileNameToDisplay:"Test_file_name.json",encrypted:!0}};e.parameters={...e.parameters,docs:{...e.parameters?.docs,source:{originalSource:`{
  args: {
    handleChange: fn(),
    field: 'fileInptuComponent',
    controlOptions: {
      fileSupportMessage: 'test support message',
      supportedFileTypes: ['json', 'txt'],
      maxFileSize: 500
    },
    disabled: false
  }
}`,...e.parameters?.docs?.source}}};t.parameters={...t.parameters,docs:{...t.parameters?.docs,source:{originalSource:`{
  args: {
    ...Base.args,
    fileNameToDisplay: 'Test_file_name.json'
  }
}`,...t.parameters?.docs?.source}}};r.parameters={...r.parameters,docs:{...r.parameters?.docs,source:{originalSource:`{
  args: {
    ...Base.args,
    fileNameToDisplay: 'Test_file_name.json',
    encrypted: true
  }
}`,...r.parameters?.docs?.source}}};const w=["Base","WithDefaultName","EncryptedWithDefaultName"];export{e as Base,r as EncryptedWithDefaultName,t as WithDefaultName,w as __namedExportsOrder,b as default};
