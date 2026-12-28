// go run examples/socks5_go.go
package main

import (
	"fmt"
	"io"
	"log"
	"net/http"
	"net/url"
	"os"
	"time"
)

func env(name, fallback string) string {
	if value, ok := os.LookupEnv(name); ok {
		return value
	}
	return fallback
}

func main() {
	proxy := &url.URL{
		Scheme: "socks5",
		Host:   env("PROXY_HOST", "127.0.0.1:8899"),
		User:   url.UserPassword(env("PROXY_USER", "user"), env("PROXY_PASS", "pass")),
	}
	client := &http.Client{
		Transport: &http.Transport{Proxy: http.ProxyURL(proxy)},
		Timeout:   30 * time.Second,
	}

	response, err := client.Get(env("TARGET", "https://example.com/"))
	if err != nil {
		log.Fatal(err)
	}
	defer response.Body.Close()
	body, err := io.ReadAll(response.Body)
	if err != nil {
		log.Fatal(err)
	}
	fmt.Println(response.StatusCode, len(body))
}
