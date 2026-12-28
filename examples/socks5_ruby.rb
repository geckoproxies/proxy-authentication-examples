# gem install socksify
# ruby examples/socks5_ruby.rb
require "socksify/http"

uri = URI(ENV.fetch("TARGET", "https://example.com/"))
host, port = ENV.fetch("PROXY_HOST", "127.0.0.1:8899").split(":")

proxy = Net::HTTP.socks_proxy(host, port.to_i, username: ENV.fetch("PROXY_USER", "user"), password: ENV.fetch("PROXY_PASS", "pass"))
proxy.start(uri.host, uri.port, use_ssl: uri.scheme == "https", open_timeout: 30, read_timeout: 30) do |http|
  response = http.get(uri.request_uri)
  puts "#{response.code} #{response.body.length}"
end
