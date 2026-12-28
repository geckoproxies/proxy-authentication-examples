// java examples/Socks5Java.java
// Java's newer HttpClient ignores a SOCKS proxy and connects directly, without an error. URLConnection uses it.
import java.net.*;

public class Socks5Java {
  static String env(String name, String fallback) {
    String value = System.getenv(name);
    return value == null ? fallback : value;
  }

  public static void main(String[] args) throws Exception {
    Authenticator.setDefault(new Authenticator() {
      @Override
      protected PasswordAuthentication getPasswordAuthentication() {
        // Only for the SOCKS5 proxy, never for a website that asks for a login
        if (!"SOCKS5".equals(getRequestingProtocol())) return null;
        return new PasswordAuthentication(env("PROXY_USER", "user"), env("PROXY_PASS", "pass").toCharArray());
      }
    });

    URI address = URI.create("socks5://" + env("PROXY_HOST", "127.0.0.1:8899"));
    Proxy proxy = new Proxy(Proxy.Type.SOCKS, new InetSocketAddress(address.getHost(), address.getPort()));

    URL target = URI.create(env("TARGET", "https://example.com/")).toURL();
    HttpURLConnection connection = (HttpURLConnection) target.openConnection(proxy);
    connection.setConnectTimeout(30_000);
    connection.setReadTimeout(30_000);
    int status = connection.getResponseCode();
    try (var in = connection.getInputStream()) {
      System.out.println(status + " " + in.readAllBytes().length);
    }
  }
}
