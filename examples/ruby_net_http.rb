# ruby examples/ruby_net_http.rb
require "net/http"

uri = URI(ENV.fetch("TARGET", "https://example.com/"))
host, port = ENV.fetch("PROXY_HOST", "127.0.0.1:8899").split(":")

http = Net::HTTP.new(uri.host, uri.port, host, port.to_i, ENV.fetch("PROXY_USER", "user"), ENV.fetch("PROXY_PASS", "pass"))
http.use_ssl = uri.scheme == "https"
http.open_timeout = http.read_timeout = 30

response = http.get(uri.request_uri)
puts "#{response.code} #{response.body.length}"
