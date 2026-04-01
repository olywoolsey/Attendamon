package com.haccarneverslaccar.attendancemonitor

import android.Manifest
import android.annotation.SuppressLint
import android.content.BroadcastReceiver
import android.content.Context
import android.content.Intent
import android.content.IntentFilter
import android.content.pm.PackageManager
import android.net.http.SslError
import android.net.wifi.ScanResult
import android.net.wifi.WifiManager
import android.os.Bundle
import android.os.Handler
import android.os.Looper
import android.util.Log
import android.webkit.JavascriptInterface
import android.webkit.SslErrorHandler
import android.webkit.WebSettings
import android.webkit.WebView
import android.webkit.WebViewClient
import android.widget.Toast
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.activity.result.contract.ActivityResultContracts
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material.icons.Icons
import androidx.compose.material.icons.filled.Build
import androidx.compose.material.icons.filled.Home
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Alignment
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp
import androidx.compose.ui.unit.sp
import androidx.compose.ui.viewinterop.AndroidView
import androidx.core.app.ActivityCompat
import androidx.navigation.NavController
import androidx.navigation.compose.NavHost
import androidx.navigation.compose.composable
import androidx.navigation.compose.currentBackStackEntryAsState
import androidx.navigation.compose.rememberNavController
import com.google.gson.Gson
import com.haccarneverslaccar.attendancemonitor.ui.theme.AttendanceMonitorTheme
import java.io.File
import java.io.FileWriter
import java.text.SimpleDateFormat
import java.util.*
import android.view.ViewGroup

// 1. Simple DTO to ensure clean JSON serialization
data class WifiResultDTO(
    val SSID: String,
    val BSSID: String,
    val level: Int,
    val frequency: Int
)

class MainActivity : ComponentActivity() {

    private lateinit var wifiManager: WifiManager
    private val handler = Handler(Looper.getMainLooper())
    private val gson = Gson()

    // --- SHARED STATE ---
    private var isRecording by mutableStateOf(false)
    private var currentRoomName by mutableStateOf("")
    private var statusMessage by mutableStateOf("Ready to record.")
    private var scanCount by mutableStateOf(0)
    private val recordedData = mutableListOf<String>()

    // Latest data available for the WebView
    private var latestWifiJson: String = "[]"
    private var activeWebView: WebView? = null

    // --- BROADCAST RECEIVER ---
    private val wifiScanReceiver = object : BroadcastReceiver() {
        override fun onReceive(context: Context, intent: Intent) {
            handleScanSuccess()
        }
    }

    // --- JAVASCRIPT INTERFACE (The Pull Method) ---
    inner class WebAppInterface {
        @JavascriptInterface
        fun getLatestScan(): String = latestWifiJson

        @JavascriptInterface
        fun startScan() {
            handler.post { startRecording() }
        }
    }

    private val requestPermissionLauncher =
        registerForActivityResult(ActivityResultContracts.RequestPermission()) { isGranted ->
            if (isGranted) triggerAggressiveScan()
        }

    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        wifiManager = applicationContext.getSystemService(Context.WIFI_SERVICE) as WifiManager

        registerReceiver(wifiScanReceiver, IntentFilter(WifiManager.SCAN_RESULTS_AVAILABLE_ACTION))

        setContent {
            AttendanceMonitorTheme {
                val navController = rememberNavController()
                Scaffold(
                    modifier = Modifier.fillMaxSize(),
                    bottomBar = { BottomNavBar(navController) }
                ) { innerPadding ->
                    NavHost(
                        navController = navController,
                        startDestination = "frontend_mode",
                        modifier = Modifier.padding(innerPadding)
                    ) {
                        composable("frontend_mode") { FrontendWebViewUI() }
                        composable("dev_mode") { DevControlPanelUI() }
                    }
                }
            }
        }
    }

    @SuppressLint("SetJavaScriptEnabled")
    @Composable
    fun FrontendWebViewUI() {
        AndroidView(
            modifier = Modifier.fillMaxSize(),
            factory = { context ->
                WebView(context).apply {
                    settings.javaScriptEnabled = true
                    settings.domStorageEnabled = true
                    settings.cacheMode = WebSettings.LOAD_NO_CACHE

                    layoutParams = ViewGroup.LayoutParams(
                        ViewGroup.LayoutParams.MATCH_PARENT,
                        ViewGroup.LayoutParams.MATCH_PARENT
                    )

                    addJavascriptInterface(WebAppInterface(), "Android")

                    webViewClient = object : WebViewClient() {
                        @SuppressLint("WebViewClientOnReceivedSslError")
                        override fun onReceivedSslError(view: WebView?, h: SslErrorHandler?, e: SslError?) {
                            h?.proceed()
                        }
                    }
                    // IMPORTANT: Use adb reverse tcp:5000 tcp:5000 in your terminal
                    loadUrl("https://anticipated-drinks-candidate-hawk.trycloudflare.com")
                    activeWebView = this
                }
            },
            update = { activeWebView = it }
        )
    }

    @Composable
    fun DevControlPanelUI() {
        Column(modifier = Modifier.fillMaxSize().padding(16.dp), horizontalAlignment = Alignment.CenterHorizontally) {
            Text("Scanner Diagnostics", fontSize = 24.sp, modifier = Modifier.padding(bottom = 20.dp))
            OutlinedTextField(value = currentRoomName, onValueChange = { currentRoomName = it }, label = { Text("Room Name") }, enabled = !isRecording, modifier = Modifier.fillMaxWidth())
            Spacer(modifier = Modifier.height(16.dp))
            Row(horizontalArrangement = Arrangement.spacedBy(16.dp)) {
                Button(onClick = { startRecording() }, enabled = !isRecording) { Text("Start") }
                Button(onClick = { stopAndSave() }, enabled = isRecording, colors = ButtonDefaults.buttonColors(containerColor = MaterialTheme.colorScheme.error)) { Text("Stop") }
            }
            Spacer(modifier = Modifier.height(20.dp))
            Card(modifier = Modifier.fillMaxWidth()) {
                Column(modifier = Modifier.padding(16.dp)) {
                    Text("Status: $statusMessage")
                    Text("Scans: $scanCount")
                }
            }
            LazyColumn(modifier = Modifier.fillMaxWidth().weight(1f).padding(top = 16.dp)) {
                items(recordedData.takeLast(10).reversed()) { Text(it, fontSize = 10.sp) }
            }
        }
    }

    @Composable
    fun BottomNavBar(navController: NavController) {
        val navBackStackEntry by navController.currentBackStackEntryAsState()
        val currentRoute = navBackStackEntry?.destination?.route
        NavigationBar {
            NavigationBarItem(
                icon = { Icon(Icons.Default.Home, "Web") },
                label = { Text("Frontend") },
                selected = currentRoute == "frontend_mode",
                onClick = { navController.navigate("frontend_mode") { launchSingleTop = true } }
            )
            NavigationBarItem(
                icon = { Icon(Icons.Default.Build, "Dev") },
                label = { Text("Dev Mode") },
                selected = currentRoute == "dev_mode",
                onClick = { navController.navigate("dev_mode") { launchSingleTop = true } }
            )
        }
    }

    private fun startRecording() {
        if (currentRoomName.isBlank()) currentRoomName = "AutoScan"
        recordedData.clear()
        recordedData.add("Timestamp,Room,SSID,BSSID,RSSI,Freq")
        scanCount = 0
        isRecording = true
        if (ActivityCompat.checkSelfPermission(this, Manifest.permission.ACCESS_FINE_LOCATION) != PackageManager.PERMISSION_GRANTED) {
            requestPermissionLauncher.launch(Manifest.permission.ACCESS_FINE_LOCATION)
        } else {
            triggerAggressiveScan()
        }
    }

    private fun triggerAggressiveScan() {
        if (!isRecording) return
        if (!wifiManager.startScan()) {
            handler.postDelayed({ triggerAggressiveScan() }, 250)
        }
    }

    private fun handleScanSuccess() {
        if (ActivityCompat.checkSelfPermission(this, Manifest.permission.ACCESS_FINE_LOCATION) != PackageManager.PERMISSION_GRANTED) return

        val results: List<ScanResult> = wifiManager.scanResults

        // Convert to DTOs for safe serialization
        val dtos = results.map { WifiResultDTO(it.SSID, it.BSSID, it.level, it.frequency) }
        latestWifiJson = gson.toJson(dtos)

        // PUSH to JavaScript
        activeWebView?.post {
            activeWebView?.evaluateJavascript("if(window.updateWifiData) window.updateWifiData('$latestWifiJson')", null)
        }

        if (isRecording) {
            scanCount++
            val ts = SimpleDateFormat("HH:mm:ss", Locale.getDefault()).format(Date())
            results.forEach { recordedData.add("$ts,$currentRoomName,${it.SSID},${it.BSSID},${it.level},${it.frequency}") }
            triggerAggressiveScan()
        }
    }

    private fun stopAndSave() {
        isRecording = false
        val file = File(getExternalFilesDir(null), "${currentRoomName}_${System.currentTimeMillis()}.csv")
        try {
            val writer = FileWriter(file)
            recordedData.forEach { writer.append(it).append("\n") }
            writer.close()
            Toast.makeText(this, "Saved to ${file.name}", Toast.LENGTH_SHORT).show()
        } catch (e: Exception) { Log.e("SaveError", e.message ?: "Error") }
    }

    override fun onDestroy() {
        super.onDestroy()
        isRecording = false
        handler.removeCallbacksAndMessages(null)
        try { unregisterReceiver(wifiScanReceiver) } catch (e: Exception) {}
    }
}