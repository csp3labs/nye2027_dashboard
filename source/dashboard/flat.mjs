import {chromium} from 'playwright-core';import fs from 'fs';

const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']});
const p=await b.newPage({viewport:{width:3250,height:2350}});p.on('pageerror',e=>console.log('ERR',e.message));await p.goto('http://localhost:8123/flat.html');await p.waitForFunction('window.ready',null,{timeout:50000});await p.screenshot({path:'geo/flat.png'});await b.close();
