const {contextBridge,ipcRenderer}=require('electron');
contextBridge.exposeInMainWorld('saveAPI',{load:()=>ipcRenderer.sendSync('load-save'),save:d=>ipcRenderer.send('write-save',d)});
