#include <WiFi.h>
#include <HTTPClient.h> // 負責發送網路請求的函式庫

// --- 請修改為你的 WiFi 資訊 ---
const char* ssid = "TP-LINK_E066";
const char* password = "61396111";

// --- 請修改為你電腦的 IP 位址 ---
// 格式為 http://[IP]:5000/update_sensor
const char* serverName = "http://192.168.1.106:5000/update_sensor"; 

void setup() {
  Serial.begin(115200);
  
  WiFi.begin(ssid, password);
  Serial.print("Connecting to WiFi");
  while (WiFi.status() != WL_CONNECTED) {
    delay(500);
    Serial.print(".");
  }
  Serial.println("\nConnected to WiFi!");
}

void loop() {
  if (WiFi.status() == WL_CONNECTED) {
    HTTPClient http;

    // 1. 設定目標 URL
    http.begin(serverName);
    
    // 2. 設定 HTTP Header (告知伺服器我們要傳送 JSON 格式)
    http.addHeader("Content-Type", "application/json");

    // 3. 準備 JSON 數據 (模擬溫濕度)
    // 如果你有實際感測器，請將 25.0 和 60.0 換成感測器的變數
    float t = 25.0 + (random(0, 100) / 10.0);
    float h = 60.0 + (random(0, 100) / 10.0);
    String httpRequestData = "{\"temperature\":" + String(t) + ", \"humidity\":" + String(h) + "}";

    // 4. 發送 POST 請求
    int httpResponseCode = http.POST(httpRequestData);

    if (httpResponseCode > 0) {
      Serial.print("HTTP Response code: ");
      Serial.println(httpResponseCode); // 成功應回傳 200
    } else {
      Serial.print("Error code: ");
      Serial.println(httpResponseCode);
    }

    // 5. 關閉連接
    http.end();
  } else {
    Serial.println("WiFi Disconnected");
  }

  delay(5000); // 每 5 秒傳送一次資料
}