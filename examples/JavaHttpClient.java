// Java 11 or newer: java examples/JavaHttpClient.java
import java.net.*;
import java.net.http.*;
import java.time.Duration;

public class JavaHttpClient {
  static String env(String name, String fallback) {
    String value = System.getenv(name);
    return value == null ? fallback : value;
  }

  public static void main(String[] args) throws Exception {
    // Without this line Java never sends a proxy password for https pages: status 407, no exception
    System.setProperty("jdk.http.auth.tunneling.disabledSchemes", "");

    URI proxy = URI.create("http://" + env("PROXY_HOST", "127.0.0.1:8899"));
    HttpClient client = HttpClient.newBuilder()
        .proxy(ProxySelector.of(new InetSocketAddress(proxy.getHost(), proxy.getPort())))
        .authenticator(new Authenticator() {
          @Override
          protected PasswordAuthentication getPasswordAuthentication() {
            // Only for the proxy, never for a website that asks for a login
            if (getRequestorType() != RequestorType.PROXY) return null;
            return new PasswordAuthentication(env("PROXY_USER", "user"), env("PROXY_PASS", "pass").toCharArray());
          }
        })
        .build();

    HttpRequest request = HttpRequest.newBuilder(URI.create(env("TARGET", "https://example.com/")))
        .timeout(Duration.ofSeconds(30)).build();
    HttpResponse<String> response = client.send(request, HttpResponse.BodyHandlers.ofString());
    System.out.println(response.statusCode() + " " + (response.body() == null ? 0 : response.body().length()));
  }
}
