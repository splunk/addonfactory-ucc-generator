import{r as m,j as e,q as i}from"./iframe-CuepS9Sg.js";import{M as o}from"./Modal-CZKukLpV.js";import{M as c}from"./Message-2l2Ghqlq.js";import{g as u}from"./messageUtil-DLEGnvWF.js";import{U as d}from"./UCCButton-CjJ62Kox.js";import"./preload-helper-BWMXw09x.js";import"./Modal-CCqZwrPq.js";import"./Box-jPLwCQmC.js";import"./Divider-B_A0QAmV.js";import"./ExclamationTriangle-_lQTTIM7.js";import"./Message-DWNkQZN4.js";const l=i(o)`
    width: 600px;
`;function n(s){const[a,p]=m.useState(s.open),t=()=>{p(!1)};return e.jsxs(l,{returnFocus:s.returnFocus,open:a,onRequestClose:t,children:[e.jsx(o.Header,{title:u(104)}),e.jsx(o.Body,{children:e.jsx(c,{appearance:"fill",type:"error",children:s.message})}),e.jsx(o.Footer,{children:e.jsx(d,{onClick:t,label:"OK"})})]})}n.__docgenInfo={description:"",methods:[],displayName:"ErrorModal",props:{message:{required:!0,tsType:{name:"string"},description:""},open:{required:!0,tsType:{name:"boolean"},description:""},returnFocus:{required:!0,tsType:{name:"ComponentProps['returnFocus']",raw:"ComponentProps<typeof Modal>['returnFocus']"},description:""}}};const B={component:n,title:"ErrorModal"},r={args:{message:"Error message",open:!0,returnFocus:()=>{}}};r.parameters={...r.parameters,docs:{...r.parameters?.docs,source:{originalSource:`{
  args: {
    message: 'Error message',
    open: true,
    returnFocus: () => {}
  }
}`,...r.parameters?.docs?.source}}};const _=["Base"];export{r as Base,_ as __namedExportsOrder,B as default};
