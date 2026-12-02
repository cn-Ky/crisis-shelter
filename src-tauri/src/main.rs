#![cfg_attr(not(debug_assertions), windows_subsystem = "windows")]

use serde::Serialize;
use siginak_core::parse_nmea;
use std::io::{BufRead, BufReader};
use std::time::{Duration, Instant};

#[derive(Serialize)]
struct Fix {
    lat: f64,
    lon: f64,
    altitude_m: Option<f64>,
    satellites: Option<u32>,
    hdop: Option<f64>,
}

#[tauri::command]
fn list_ports() -> Result<Vec<String>, String> {
    serialport::available_ports()
        .map(|p| p.into_iter().map(|x| x.port_name).collect())
        .map_err(|e| e.to_string())
}

/// Seri porttan NMEA okur; geçerli ilk konumu döndürür. Ağ kullanmaz.
/// Port adı, yalnızca sistemin listelediği portlarla sınırlıdır.
#[tauri::command]
fn read_fix(port: String, baud: u32, timeout_secs: u64) -> Result<Fix, String> {
    let known = serialport::available_ports().map_err(|e| e.to_string())?;
    if !known.iter().any(|p| p.port_name == port) {
        return Err("Bilinmeyen port".into());
    }
    let timeout = Duration::from_secs(timeout_secs.clamp(5, 600));
    let handle = serialport::new(&port, baud)
        .timeout(Duration::from_millis(500))
        .open()
        .map_err(|e| format!("Port açılamadı: {e}"))?;
    let mut reader = BufReader::new(handle);
    let (start, mut line) = (Instant::now(), String::new());
    let mut best: Option<Fix> = None;
    while start.elapsed() < timeout {
        line.clear();
        match reader.read_line(&mut line) {
            Ok(0) => continue,
            Ok(_) => {
                if let Some(u) = parse_nmea(&line) {
                    if let (true, Some(lat), Some(lon)) = (u.valid, u.lat, u.lon) {
                        let f = Fix { lat, lon, altitude_m: u.altitude_m, satellites: u.satellites, hdop: u.hdop };
                        // GGA (irtifa/uydu içerir) gelirse hemen dön; yoksa RMC konumunu sakla.
                        if u.altitude_m.is_some() { return Ok(f); }
                        best = Some(f);
                    }
                }
            }
            Err(e) if e.kind() == std::io::ErrorKind::TimedOut => {
                if let Some(f) = best.take() { return Ok(f); }
            }
            Err(e) => return Err(format!("Okuma hatası: {e}")),
        }
    }
    best.ok_or_else(|| "Süre doldu: geçerli konum alınamadı (açık gökyüzü gerekir).".into())
}

fn main() {
    tauri::Builder::default()
        .invoke_handler(tauri::generate_handler![list_ports, read_fix])
        .run(tauri::generate_context!())
        .expect("Sığınak başlatılamadı");
}
