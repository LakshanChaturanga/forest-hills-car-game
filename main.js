const {app,BrowserWindow}=require('electron');
const path=require('path'),fs=require('fs');
app.commandLine.appendSwitch('autoplay-policy','no-user-gesture-required');
app.setAppUserModelId('com.lakshan.foresthills');
app.whenReady().then(()=>{
  const icon=['icon.ico','icon.png','build/icon.ico','build/icon.png'].map(f=>path.join(__dirname,f)).find(f=>fs.existsSync(f));
  const w=new BrowserWindow({width:1280,height:720,fullscreen:true,title:'Forest Hills',icon,autoHideMenuBar:true,backgroundColor:'#0a140e'});
  w.setMenuBarVisibility(false);
  w.loadFile('index.html');
  // the game page sends commands through the window title (cmd:fs:1 / cmd:fs:0 / cmd:quit)
  w.on('page-title-updated',(e,t)=>{
    if(!t.startsWith('cmd:'))return;
    e.preventDefault();
    const [,c,v]=t.split(':');
    if(c==='fs')w.setFullScreen(v==='1');
    if(c==='quit')app.quit();
  });
  const tell=v=>w.webContents.executeJavaScript('window.onFS&&window.onFS('+v+')').catch(()=>{});
  w.on('enter-full-screen',()=>tell(true));
  w.on('leave-full-screen',()=>tell(false));
  w.webContents.on('before-input-event',(e,i)=>{
    if(i.type==='keyDown'&&i.key==='F11'){e.preventDefault();w.setFullScreen(!w.isFullScreen())}
  });
});
app.on('window-all-closed',()=>app.quit());
