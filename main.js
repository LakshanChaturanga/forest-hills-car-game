const {app,BrowserWindow}=require('electron');
const path=require('path');
app.commandLine.appendSwitch('autoplay-policy','no-user-gesture-required');
app.setAppUserModelId('com.lakshan.foresthills');
app.whenReady().then(()=>{
  const w=new BrowserWindow({width:1280,height:720,title:'Forest Hills',icon:path.join(__dirname,'build','icon.ico'),autoHideMenuBar:true});
  w.maximize();
  w.loadFile('index.html');
});
app.on('window-all-closed',()=>app.quit());
