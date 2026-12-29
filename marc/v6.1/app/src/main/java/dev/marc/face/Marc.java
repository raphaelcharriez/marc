package dev.marc.face;

import android.app.Activity;
import android.bluetooth.BluetoothManager;
import android.bluetooth.le.*;
import android.content.*;
import android.content.pm.PackageManager;
import android.graphics.*;
import android.os.*;
import android.provider.MediaStore;
import android.speech.RecognizerIntent;
import android.speech.tts.TextToSpeech;
import android.view.*;
import android.webkit.*;
import java.util.*;
import java.io.*;
import org.json.JSONObject;

public final class Marc extends Activity {
    private static final String SCAN="android.permission.BLUETOOTH_SCAN";
    private final Handler handler=new Handler(Looper.getMainLooper());
    private WebView face;
    private TextToSpeech voice;
    private boolean ready,active,scanning;
    private BluetoothLeScanner scanner;
    private void send(String event,String value){
        if(!isDestroyed()) face.evaluateJavascript("window.receive("+JSONObject.quote(event)+","+JSONObject.quote(value)+")",null);
    }
    private void message(String s){send("status",s);}
    @Override public void onCreate(Bundle state){
        super.onCreate(state);
        face=new WebView(this);
        face.setBackgroundColor(Color.BLACK);
        WebSettings settings=face.getSettings();
        settings.setJavaScriptEnabled(true);
        settings.setDomStorageEnabled(true);
        settings.setAllowFileAccess(false);
        settings.setAllowContentAccess(false);
        settings.setBlockNetworkLoads(true);
        face.setWebViewClient(new WebViewClient(){
            @Override public boolean shouldOverrideUrlLoading(WebView v,WebResourceRequest r){return true;}
        });
        face.addJavascriptInterface(new Controls(),"Handset");
        setContentView(face);
        try(InputStream html=getAssets().open("face.html")){
            ByteArrayOutputStream content=new ByteArrayOutputStream(); byte[] buf=new byte[4096]; int n;
            while((n=html.read(buf))!=-1)content.write(buf,0,n);
            face.loadDataWithBaseURL("https://marc.invalid/",content.toString("UTF-8"),"text/html","UTF-8",null);
        }catch(IOException ex){throw new IllegalStateException(ex);}
        voice=new TextToSpeech(this,result->ready=result==TextToSpeech.SUCCESS);
    }
    private void immersive(){
        WindowInsetsController c=getWindow().getInsetsController();
        if(c!=null){
            c.setSystemBarsBehavior(WindowInsetsController.BEHAVIOR_SHOW_TRANSIENT_BARS_BY_SWIPE);
            c.hide(WindowInsets.Type.systemBars());
        }
    }
    @Override protected void onResume(){super.onResume();active=true;face.onResume();immersive();}
    @Override protected void onPause(){active=false;stopScan();face.onPause();if(voice!=null)voice.stop();super.onPause();}
    @Override protected void onDestroy(){stopScan();if(voice!=null)voice.shutdown();face.destroy();super.onDestroy();}
    private java.net.HttpURLConnection endpoint(String profile) throws Exception {
        if(profile==null) return (java.net.HttpURLConnection)new java.net.URL("http://127.0.0.1:17851/events").openConnection(java.net.Proxy.NO_PROXY);
        JSONObject config=new JSONObject(profile);
        String ip=config.getString("ip"), token=config.getString("token");
        if(!android.util.Patterns.IP_ADDRESS.matcher(ip).matches()||ip.contains(":")||
            !java.net.InetAddress.getByName(ip).isSiteLocalAddress()||!token.matches("[0-9a-f]{64}"))
            throw new IOException("Invalid profile");
        java.security.cert.CertificateFactory factory=java.security.cert.CertificateFactory.getInstance("X.509");
        java.security.cert.X509Certificate certificate=(java.security.cert.X509Certificate)factory.generateCertificate(
            new ByteArrayInputStream(config.getString("certificate").getBytes("US-ASCII")));
        certificate.checkValidity();
        java.security.KeyStore store=java.security.KeyStore.getInstance(java.security.KeyStore.getDefaultType());
        store.load(null,null);store.setCertificateEntry("core",certificate);
        javax.net.ssl.TrustManagerFactory trust=javax.net.ssl.TrustManagerFactory.getInstance(javax.net.ssl.TrustManagerFactory.getDefaultAlgorithm());
        trust.init(store);
        javax.net.ssl.SSLContext context=javax.net.ssl.SSLContext.getInstance("TLS");
        context.init(null,trust.getTrustManagers(),null);
        javax.net.ssl.HttpsURLConnection c=(javax.net.ssl.HttpsURLConnection)new java.net.URL("https://"+ip+":17852/events").openConnection(java.net.Proxy.NO_PROXY);
        c.setSSLSocketFactory(context.getSocketFactory());
        c.setRequestProperty("Authorization","Bearer "+token);
        return c;
    }
    private void importProfile(Intent data){
        try(InputStream in=getContentResolver().openInputStream(data.getData())){
            ByteArrayOutputStream buf=new ByteArrayOutputStream();byte[] block=new byte[1024];int n;
            while((n=in.read(block))!=-1){
                if(buf.size()+n>8192)throw new IOException();
                buf.write(block,0,n);
            }
            String profile=buf.toString("UTF-8");
            endpoint(profile).disconnect();
            getPreferences(MODE_PRIVATE).edit().putString("core",profile).apply();
            message("Profile imported. Enable Core and send a message to test Wi-Fi.");
        }catch(Exception ex){message("Invalid or expired profile. Previous settings kept.");}
    }
    private void ask(String envelope){
        final boolean reportOnly=envelope.startsWith("snapshot:");
        final String request=reportOnly?envelope.substring(9):envelope;
        final Intent battery=registerReceiver(null,new IntentFilter(Intent.ACTION_BATTERY_CHANGED));
        final String profile=getPreferences(MODE_PRIVATE).getString("core",null);
        new Thread(()->{
            java.net.HttpURLConnection c=null;
            JSONObject response=new JSONObject();
            try{
                JSONObject j=new JSONObject(request);
                response.put("id",j.getInt("id"));
                JSONObject event=new JSONObject(j.getString("data"));
                if(reportOnly||event.has("status")){
                    JSONObject health=event.getJSONObject("status");
                    if(battery!=null){
                        int scale=battery.getIntExtra(BatteryManager.EXTRA_SCALE,0),level=battery.getIntExtra(BatteryManager.EXTRA_LEVEL,-1);
                        if(scale>0&&level>=0)health.put("battery",Math.round(level*100f/scale));
                        if(battery.hasExtra(BatteryManager.EXTRA_TEMPERATURE))health.put("temp",battery.getIntExtra(BatteryManager.EXTRA_TEMPERATURE,0)/10.0);
                        health.put("charging",battery.getIntExtra(BatteryManager.EXTRA_PLUGGED,0)!=0);
                    }
                    health.put("ble",checkSelfPermission(SCAN)==PackageManager.PERMISSION_GRANTED);
                }
                c=endpoint(profile);
                c.setRequestProperty("X-Marc-Client","android");
                c.setInstanceFollowRedirects(false);
                c.setConnectTimeout(2500);c.setReadTimeout(31000);c.setDoOutput(true);
                c.setRequestProperty("X-Marc-Local","1");
                c.setRequestProperty("Content-Type","application/json");
                try(OutputStream out=c.getOutputStream()){out.write(event.toString().getBytes("UTF-8"));}
                try(InputStream in=c.getInputStream()){
                    ByteArrayOutputStream out=new ByteArrayOutputStream();
                    byte[] buf=new byte[1024];int n;
                    while((n=in.read(buf))!=-1&&out.size()<8192)out.write(buf,0,n);
                    response.put("reply",new JSONObject(out.toString("UTF-8")));
                }
            }catch(Exception ignored){}finally{if(c!=null)c.disconnect();}
            handler.post(()->{if(!isFinishing()&&!isDestroyed())send(reportOnly?"snapshot":"model",response.toString());});
        },"MarcLocal").start();
    }
    public final class Controls {
        @JavascriptInterface public void request(String action,String data){
            runOnUiThread(()->{
                if(!active||isDestroyed())return;
                try{
                    switch(action){
                    case "pair":
                        startActivityForResult(new Intent(Intent.ACTION_OPEN_DOCUMENT).addCategory(Intent.CATEGORY_OPENABLE).setType("*/*"),13);
                        break;
                    case "unpair":
                        getPreferences(MODE_PRIVATE).edit().remove("core").apply();message("Wi-Fi profile removed.");break;
                    case "brain": ask(data);break;
                    case "talk":
                        Intent i=new Intent(RecognizerIntent.ACTION_RECOGNIZE_SPEECH);
                        i.putExtra(RecognizerIntent.EXTRA_LANGUAGE_MODEL,RecognizerIntent.LANGUAGE_MODEL_FREE_FORM);
                        i.putExtra(RecognizerIntent.EXTRA_LANGUAGE,"en-US");
                        i.putExtra(RecognizerIntent.EXTRA_PREFER_OFFLINE,true);
                        if(voice!=null)voice.stop();
                        startActivityForResult(i,10);break;
                    case "speak":
                        if(ready&&voice!=null)voice.speak(data.substring(0,Math.min(250,data.length())),TextToSpeech.QUEUE_FLUSH,null,"marc");
                        else message("Speech output unavailable. Check your phone’s speech settings.");
                        break;
                    case "photo":startActivityForResult(new Intent(MediaStore.ACTION_IMAGE_CAPTURE),11);break;
                    case "scan":
                        if(checkSelfPermission(SCAN)!=PackageManager.PERMISSION_GRANTED)requestPermissions(new String[]{SCAN},12);
                        else startScan();
                        break;
                    }
                }catch(ActivityNotFoundException|SecurityException|IllegalStateException ex){message("This service is unavailable. Try typing instead.");}
            });
        }
    }
    @Override public void onRequestPermissionsResult(int id,String[] permissions,int[] results){
        super.onRequestPermissionsResult(id,permissions,results);
        if(id==12&&results.length>0&&results[0]==PackageManager.PERMISSION_GRANTED)startScan();
        else message("Scan skipped. The face works without Bluetooth.");
    }
    private final ScanCallback callback=new ScanCallback(){
        @Override public void onScanResult(int kind,ScanResult r){if(scanning){stopScan();message("Marc service detected. No connection or commands sent.");}}
        @Override public void onScanFailed(int code){if(scanning){stopScan();message("Scan failed ("+code+"). Check Bluetooth.");}}
    };
    private final Runnable expire=()->{stopScan();message("No Marc service found. Check the controller and Bluetooth.");};
    private void stopScan(){
        handler.removeCallbacks(expire);
        if(scanning){scanning=false;try{scanner.stopScan(callback);}catch(RuntimeException ignored){}}
    }
    private void startScan(){
        if(scanning)return;
        try{
            BluetoothManager mgr=getSystemService(BluetoothManager.class);
            if(mgr==null||mgr.getAdapter()==null||(scanner=mgr.getAdapter().getBluetoothLeScanner())==null){message("Turn on Bluetooth to scan.");return;}
            ScanFilter f=new ScanFilter.Builder().setServiceUuid(ParcelUuid.fromString("977e1000-5182-468b-b190-1bb9a73716a3")).build();
            scanning=true;message("Looking for Marc for 8 seconds…");
            scanner.startScan(Collections.singletonList(f),new ScanSettings.Builder().build(),callback);
            handler.postDelayed(expire,8000);
        }catch(RuntimeException ex){stopScan();message("Bluetooth scan unavailable.");}
    }
    @Override protected void onActivityResult(int code,int result,Intent data){
        super.onActivityResult(code,result,data);
        if(result!=RESULT_OK||data==null){message("Cancelled.");return;}
        if(code==13){importProfile(data);return;}
        if(code==10){
            ArrayList<String> text=data.getStringArrayListExtra(RecognizerIntent.EXTRA_RESULTS);
            if(text!=null&&!text.isEmpty())handler.post(()->send("text",text.get(0)));
            else message("I missed that. Try typing.");
        }else if(code==11){
            Object thumb=data.getParcelableExtra("data");
            if(!(thumb instanceof Bitmap)){message("The camera did not return a preview.");return;}
            Bitmap b=(Bitmap)thumb;
            int[] bins=new int[9];float[] hsv=new float[3];
            for(int y=0;y<32;y++)for(int x=0;x<32;x++){
                Color.colorToHSV(b.getPixel(x*b.getWidth()/32,y*b.getHeight()/32),hsv);
                bins[hsv[2]<.18?0:hsv[1]<.20?(hsv[2]>.8?1:2):3+(int)((hsv[0]+30)%360/60)]++;
            }
            int best=0;for(int i=1;i<bins.length;i++)if(bins[i]>bins[best])best=i;
            String color=new String[]{"black","white","gray","red","yellow","green","cyan","blue","magenta"}[best];
            handler.post(()->send("color",color));
        }
    }
}
