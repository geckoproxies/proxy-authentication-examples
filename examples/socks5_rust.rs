// cargo add reqwest --features blocking,socks
use std::{env, time::Duration};

fn main() -> Result<(), Box<dyn std::error::Error>> {
    let var = |name: &str, fallback: &str| env::var(name).unwrap_or(fallback.to_string());

    let proxy = reqwest::Proxy::all(format!("socks5h://{}", var("PROXY_HOST", "127.0.0.1:8899")))?
        .basic_auth(&var("PROXY_USER", "user"), &var("PROXY_PASS", "pass"));
    let client = reqwest::blocking::Client::builder()
        .proxy(proxy)
        .timeout(Duration::from_secs(30))
        .build()?;

    let response = client.get(var("TARGET", "https://example.com/")).send()?;
    println!("{} {}", response.status().as_u16(), response.text()?.len());
    Ok(())
}
