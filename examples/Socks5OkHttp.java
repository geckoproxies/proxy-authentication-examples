// Gradle: implementation("com.squareup.okhttp3:okhttp:5.5.1")
import java.net.*;
import java.time.Duration;
import okhttp3.OkHttpClient;
import okhttp3.Request;
import okhttp3.Response;

public class Socks5OkHttp {
  static String env(String name, String fallback) {
    String value = System.getenv(name);
    return value == null ? fallback : value;
  }

  public static void main(String[] args) throws Exception {
    // proxyAuthenticator is only for HTTP proxies. For SOCKS5, the login comes from Java's own Authenticator
    Authenticator.setDefault(new Authenticator() {
      @Override
      protected PasswordAuthentication getPasswordAuthentication() {
        if (!"SOCKS5".equals(getRequestingProtocol())) return null;
        return new PasswordAuthentication(env("PROXY_USER", "user"), env("PROXY_PASS", "pass").toCharArray());
      }
    });

    URI proxy = URI.create("socks5://" + env("PROXY_HOST", "127.0.0.1:8899"));
    OkHttpClient client = new OkHttpClient.Builder()
        .proxy(new Proxy(Proxy.Type.SOCKS, new InetSocketAddress(proxy.getHost(), proxy.getPort())))
        .callTimeout(Duration.ofSeconds(30))
        .build();

    Request request = new Request.Builder().url(env("TARGET", "https://example.com/")).build();
    try (Response response = client.newCall(request).execute()) {
      System.out.println(response.code() + " " + response.body().string().length());
    }
  }
}
