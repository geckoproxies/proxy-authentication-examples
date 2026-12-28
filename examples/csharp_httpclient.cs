// .NET 10 or newer: dotnet run examples/csharp_httpclient.cs
using System.Net;

string Env(string name, string fallback) => Environment.GetEnvironmentVariable(name) ?? fallback;

var handler = new HttpClientHandler
{
    Proxy = new WebProxy($"http://{Env("PROXY_HOST", "127.0.0.1:8899")}")
    {
        Credentials = new NetworkCredential(Env("PROXY_USER", "user"), Env("PROXY_PASS", "pass")),
    },
};
using var client = new HttpClient(handler) { Timeout = TimeSpan.FromSeconds(30) };

using var response = await client.GetAsync(Env("TARGET", "https://example.com/"));
Console.WriteLine($"{(int)response.StatusCode} {(await response.Content.ReadAsStringAsync()).Length}");
