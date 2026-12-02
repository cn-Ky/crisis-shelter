//! Donanımdan ve arayüzden bağımsız, testli çekirdek: NMEA 0183 çözümleme.

#[derive(Debug, Clone, PartialEq, Default)]
pub struct Update {
    pub lat: Option<f64>,
    pub lon: Option<f64>,
    pub altitude_m: Option<f64>,
    pub satellites: Option<u32>,
    pub hdop: Option<f64>,
    /// false: alıcı geçerli konum olmadığını bildiriyor.
    pub valid: bool,
}

fn checksum_ok(line: &str) -> Option<&str> {
    let body = line.trim().strip_prefix('$')?;
    let (data, sum) = body.rsplit_once('*')?;
    let expected = u8::from_str_radix(sum.get(0..2)?, 16).ok()?;
    (sum.len() == 2 && data.bytes().fold(0u8, |a, b| a ^ b) == expected).then_some(data)
}

/// "ddmm.mmmm" + yön harfi -> ondalık derece.
fn coordinate(value: &str, hemi: &str, max: f64) -> Option<f64> {
    let raw: f64 = value.parse().ok()?;
    if !raw.is_finite() || raw < 0.0 {
        return None;
    }
    let degrees = (raw / 100.0).floor();
    let minutes = raw - degrees * 100.0;
    let result = degrees + minutes / 60.0;
    if minutes >= 60.0 || result > max {
        return None;
    }
    match hemi {
        "N" | "E" => Some(result),
        "S" | "W" => Some(-result),
        _ => None,
    }
}

/// GGA ve RMC cümlelerini çözer. Bozuk sağlama toplamı veya başka cümle: None.
pub fn parse_nmea(line: &str) -> Option<Update> {
    let f: Vec<&str> = checksum_ok(line)?.split(',').collect();
    let kind = f.first()?.get(2..)?;
    let mut u = Update::default();
    let (lat_i, status_ok) = match kind {
        "GGA" if f.len() >= 10 => {
            u.satellites = f[7].parse().ok();
            u.hdop = f[8].parse().ok();
            u.altitude_m = f[9].parse().ok();
            (2, matches!(f[6], "1" | "2" | "3" | "4" | "5"))
        }
        "RMC" if f.len() >= 7 => (3, f[2] == "A" && f.get(12) != Some(&"N")),
        _ => return None,
    };
    if status_ok {
        u.lat = coordinate(f[lat_i], f[lat_i + 1], 90.0);
        u.lon = coordinate(f[lat_i + 2], f[lat_i + 3], 180.0);
        u.valid = u.lat.is_some() && u.lon.is_some();
    }
    if !u.valid {
        u.lat = None;
        u.lon = None;
        u.altitude_m = None;
    }
    Some(u)
}

#[cfg(test)]
mod tests {
    use super::*;

    fn sentence(data: &str) -> String {
        format!("${}*{:02X}\r\n", data, data.bytes().fold(0u8, |a, b| a ^ b))
    }

    #[test]
    fn parses_reference_gga() {
        let u = parse_nmea("$GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*47").unwrap();
        assert!(u.valid);
        assert!((u.lat.unwrap() - 48.1173).abs() < 1e-4);
        assert!((u.lon.unwrap() - 11.516667).abs() < 1e-4);
        assert_eq!(u.satellites, Some(8));
        assert_eq!(u.altitude_m, Some(545.4));
    }

    #[test]
    fn parses_reference_rmc() {
        let u = parse_nmea("$GPRMC,123519,A,4807.038,N,01131.000,E,022.4,084.4,230394,003.1,W*6A").unwrap();
        assert!(u.valid);
    }

    #[test]
    fn rejects_bad_checksum_and_garbage() {
        assert!(parse_nmea("$GPGGA,123519,4807.038,N,01131.000,E,1,08,0.9,545.4,M,46.9,M,,*48").is_none());
        for s in ["", "$", "$*00", "merhaba", "$GP*17", "$ğ*00"] {
            assert!(parse_nmea(s).is_none(), "{s}");
        }
    }

    #[test]
    fn void_fix_has_no_position() {
        let u = parse_nmea(&sentence("GNRMC,1,V,4807.038,N,01131.000,E,,,1,,")).unwrap();
        assert!(!u.valid && u.lat.is_none());
        let u = parse_nmea(&sentence("GNGGA,1,4807.038,N,01131.000,E,0,00,,,M,,M,,")).unwrap();
        assert!(!u.valid && u.lat.is_none());
    }

    #[test]
    fn southern_western_and_out_of_range() {
        let u = parse_nmea(&sentence("GNRMC,1,A,3351.000,S,07040.000,W,,,1,,")).unwrap();
        assert!(u.lat.unwrap() < 0.0 && u.lon.unwrap() < 0.0);
        let u = parse_nmea(&sentence("GNRMC,1,A,9960.000,N,07040.000,E,,,1,,")).unwrap();
        assert!(!u.valid);
    }
}
