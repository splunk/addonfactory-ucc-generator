import{H as i}from"./ControlWrapper-C2sAYNt0.js";import{w as s}from"./withControlGroup-WUUjjolO.js";import"./iframe-CuepS9Sg.js";import"./preload-helper-BWMXw09x.js";import"./Date-DK-zlGUn.js";import"./ChevronLeft-DFuRsOLp.js";import"./ChevronRight-B9j7K6Ly.js";import"./ExclamationTriangle-_lQTTIM7.js";import"./Box-jPLwCQmC.js";import"./MarkdownMessage-7M0F9xuU.js";import"./Link-BkiviJEK.js";import"./Divider-B_A0QAmV.js";import"./CollapsiblePanel-5-_ggaMH.js";import"./SVGInternal-CF8gfpMi.js";import"./Number-NF4_tV7b.js";import"./Menu-Bwoe4yaP.js";import"./Heading-CwOAUmTD.js";import"./_baseDifference-CjOu7kMN.js";import"./script-CaEx-9oo.js";import"./url-DlyuaHNv.js";import"./url-Aph8iRKR.js";import"./util-B0NGkE0B.js";import"./messageUtil-DLEGnvWF.js";import"./textUtils-B38nSWCN.js";import"./api-LbmDgDH6.js";import"./DatePickerComponent-BqFUulZZ.js";import"./Group-CxbG2YOq.js";const W={component:i,title:"HelpLinkComponent",decorators:[s]},n={args:{controlOptions:{text:"example text",link:"example/reflink"}}},t={args:{controlOptions:{text:"Help as text with link assigned to [[here]] word",links:[{slug:"here",link:"https://splunk.github.io/addonfactory-ucc-generator/",linkText:"this"}]}}},e={args:{controlOptions:{text:`Help text 
 displayed 
 in many lines`,links:[{slug:"here",link:"https://splunk.github.io/addonfactory-ucc-generator/",linkText:"this"}]}}},o={args:{controlOptions:{text:`First Line
 Second Line 
[[link]]
 Last line`,links:[{slug:"link",link:"https://splunk.github.io/addonfactory-ucc-generator/",linkText:"Link Line"}]}}},r={args:{controlOptions:{text:`First Line
 Second Line 
 Last line`,link:"https://splunk.github.io/addonfactory-ucc-generator/"}}};n.parameters={...n.parameters,docs:{...n.parameters?.docs,source:{originalSource:`{
  args: {
    controlOptions: {
      text: 'example text',
      link: 'example/reflink'
    }
  }
}`,...n.parameters?.docs?.source}}};t.parameters={...t.parameters,docs:{...t.parameters?.docs,source:{originalSource:`{
  args: {
    controlOptions: {
      text: 'Help as text with link assigned to [[here]] word',
      links: [{
        slug: 'here',
        link: 'https://splunk.github.io/addonfactory-ucc-generator/',
        linkText: 'this'
      }]
    }
  }
}`,...t.parameters?.docs?.source}}};e.parameters={...e.parameters,docs:{...e.parameters?.docs,source:{originalSource:`{
  args: {
    controlOptions: {
      text: 'Help text \\n displayed \\n in many lines',
      links: [{
        slug: 'here',
        link: 'https://splunk.github.io/addonfactory-ucc-generator/',
        linkText: 'this'
      }]
    }
  }
}`,...e.parameters?.docs?.source}}};o.parameters={...o.parameters,docs:{...o.parameters?.docs,source:{originalSource:`{
  args: {
    controlOptions: {
      text: 'First Line\\n Second Line \\n[[link]]\\n Last line',
      links: [{
        slug: 'link',
        link: 'https://splunk.github.io/addonfactory-ucc-generator/',
        linkText: 'Link Line'
      }]
    }
  }
}`,...o.parameters?.docs?.source}}};r.parameters={...r.parameters,docs:{...r.parameters?.docs,source:{originalSource:`{
  args: {
    controlOptions: {
      text: 'First Line\\n Second Line \\n Last line',
      link: 'https://splunk.github.io/addonfactory-ucc-generator/'
    }
  }
}`,...r.parameters?.docs?.source}}};const _=["Base","HelpAsTextWithLinks","HelpNoLinksInManyLines","HelpManyLinesAndLink","OneLinkManyLines"];export{n as Base,t as HelpAsTextWithLinks,o as HelpManyLinesAndLink,e as HelpNoLinksInManyLines,r as OneLinkManyLines,_ as __namedExportsOrder,W as default};
