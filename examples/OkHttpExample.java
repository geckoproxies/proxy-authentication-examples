// Gradle: implementation("com.squareup.okhttp3:okhttp:5.5.1")
import java.net.*;
import java.time.Duration;
import okhttp3.*;

public class OkHttpExample {
  static String env(String name, String fallback) {
    String value = System.getenv(name);
    return value == null ? fallback : value;
  }

  public static void main(String[] args) throws Exception {
    URI proxy = URI.create("http://" + env("PROXY_HOST", "127.0.0.1:8899"));
    String login = Credentials.basic(env("PROXY_USER", "user"), env("PROXY_PASS", "pass"));

    OkHttpClient client = new OkHttpClient.Builder()
        .proxy(new Proxy(Proxy.Type.HTTP, new InetSocketAddress(proxy.getHost(), proxy.getPort())))
        .proxyAuthenticator((route, response) -> {
          // Already sent and refused: stop. Without this line OkHttp tries the same wrong login again and again
          if (response.request().header("Proxy-Authorization") != null) return null;
          return response.request().newBuilder().header("Proxy-Authorization", login).build();
        })
        .callTimeout(Duration.ofSeconds(30))
        .build();

    Request request = new Request.Builder().url(env("TARGET", "https://example.com/")).build();
    try (Response response = client.newCall(request).execute()) {
      System.out.println(response.code() + " " + response.body().string().length());
    }
  }
}
