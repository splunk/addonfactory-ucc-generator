import{r as d,j as m}from"./iframe-CuepS9Sg.js";import{T as s}from"./ControlWrapper-C2sAYNt0.js";import{w as c}from"./withControlGroup-WUUjjolO.js";import"./preload-helper-BWMXw09x.js";import"./Date-DK-zlGUn.js";import"./ChevronLeft-DFuRsOLp.js";import"./ChevronRight-B9j7K6Ly.js";import"./ExclamationTriangle-_lQTTIM7.js";import"./Box-jPLwCQmC.js";import"./MarkdownMessage-7M0F9xuU.js";import"./Link-BkiviJEK.js";import"./Divider-B_A0QAmV.js";import"./CollapsiblePanel-5-_ggaMH.js";import"./SVGInternal-CF8gfpMi.js";import"./Number-NF4_tV7b.js";import"./Menu-Bwoe4yaP.js";import"./Heading-CwOAUmTD.js";import"./_baseDifference-CjOu7kMN.js";import"./script-CaEx-9oo.js";import"./url-DlyuaHNv.js";import"./url-Aph8iRKR.js";import"./util-B0NGkE0B.js";import"./messageUtil-DLEGnvWF.js";import"./textUtils-B38nSWCN.js";import"./api-LbmDgDH6.js";import"./DatePickerComponent-BqFUulZZ.js";import"./Group-CxbG2YOq.js";const{fn:a}=__STORYBOOK_MODULE_TEST__,k={component:s,title:"TextAreaComponent",render:o=>{const[l,i]=d.useState(o.value);return m.jsx(s,{...o,handleChange:(p,t)=>{i(t),o.handleChange(p,t)},value:l})},decorators:[c]},e={args:{handleChange:a(),value:"",field:"field",error:!1,controlOptions:{rowsMax:10,rowsMin:2},disabled:!1,encrypted:!1}},r={args:{handleChange:a(),value:`visbile text 
multiple lanes`,field:"field",error:!1,controlOptions:{rowsMax:10,rowsMin:2},disabled:!1,encrypted:!1}},n={args:{handleChange:a(),value:`none visbile text 
multiple lanes`,field:"field",error:!1,controlOptions:{rowsMax:10,rowsMin:2},disabled:!1,encrypted:!0}};e.parameters={...e.parameters,docs:{...e.parameters?.docs,source:{originalSource:`{
  args: {
    handleChange: fn(),
    value: '',
    field: 'field',
    error: false,
    controlOptions: {
      rowsMax: 10,
      rowsMin: 2
    },
    disabled: false,
    encrypted: false
  }
}`,...e.parameters?.docs?.source}}};r.parameters={...r.parameters,docs:{...r.parameters?.docs,source:{originalSource:`{
  args: {
    handleChange: fn(),
    value: \`visbile text 
multiple lanes\`,
    field: 'field',
    error: false,
    controlOptions: {
      rowsMax: 10,
      rowsMin: 2
    },
    disabled: false,
    encrypted: false
  }
}`,...r.parameters?.docs?.source}}};n.parameters={...n.parameters,docs:{...n.parameters?.docs,source:{originalSource:`{
  args: {
    handleChange: fn(),
    value: \`none visbile text 
multiple lanes\`,
    field: 'field',
    error: false,
    controlOptions: {
      rowsMax: 10,
      rowsMin: 2
    },
    disabled: false,
    encrypted: true
  }
}`,...n.parameters?.docs?.source}}};const q=["Base","UnEncrypted","Encrypted"];export{e as Base,n as Encrypted,r as UnEncrypted,q as __namedExportsOrder,k as default};
