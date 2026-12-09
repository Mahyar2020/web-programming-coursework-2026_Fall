# Week 5 submission trace / 5. Hafta gönderim izi

The companion workshop distinguishes a blocked form, a submission handled
in the page, and an actual browser navigation. It does not reserve seats
or store data. Bu atölye engellenen gönderimi, sayfada işlenen gönderimi
ve hedef sayfaya gezinmeyi ayırır. Yer ayırmaz ve veri saklamaz.

## Run / Çalıştırın

Open a terminal in the course folder containing `package.json`.
`package.json` dosyasının bulunduğu ders klasöründe terminal açın.

```text
npm run serve:submit-trace
```

Leave the server running and open the address in your browser.
Sunucuyu çalışır durumda bırakıp adresi tarayıcıda açın.

- English: http://localhost:8085/
- Türkçe: http://localhost:8085/tr.html

If port 8085 is busy, check whether the workshop is already running.
Alternatively run `node scripts/serve-static.mjs labs/week-05-submit-trace 8185`
and use port 8185 in the browser. Stop the server with Ctrl+C in its terminal.

8085 kullanımdaysa önce atölyenin çalışıp çalışmadığına bakın. İsterseniz
`node scripts/serve-static.mjs labs/week-05-submit-trace 8185` komutunu
çalıştırıp tarayıcıda 8185'i kullanın. Sunucuyu kendi terminalinde Ctrl+C
ile kapatın.

## Observe / Gözlemleyin

In Developer Tools, set Network to preserve the request log and show
document requests. Compare the event trace with what appears there.
Geliştirici Araçları'nın Ağ panelinde kaydı koruyup belge isteklerini
gösterin. Ağ kaydını olay iziyle karşılaştırın.

| Attempt / Deneme | Evidence / Kanıt |
| --- | --- |
| Blank `requestSubmit(check)` | `invalid`, `valueMissing`, no submit event or navigation / `submit` olayı ve gezinme yok |
| `2` with `requestSubmit(check)` | `submitter = #check`, `party=2`, `intent=check`, no navigation / gezinme yok |
| `2` with `requestSubmit()` | No submitter, `party=2` but no `intent` / Gönderen düğme ve `intent` yok |
| Enter in the input with `2` | In tested Chrome, `#preview` submits / Denenen Chrome'da `#preview` gönderir |
| Blank direct `submit()` | Document navigation to a static destination with `?party=` / Sorguyla hedef statik sayfa açılır |

The destination is not a receipt for a real transaction. The address query
and Network response are evidence of navigation only. Hedef gerçek bir
işlemin alındısı değildir. Adresteki sorgu ve Ağ panelindeki yanıt yalnızca
gezinmeyi kanıtlar.

## Check / Doğrulayın

```text
npm run test:submit-trace
```

Expect **Submission trace passed**. Static verification checks the controls,
files and destinations. It does not perform the browser trials.
Bu denetim denetimleri, dosyaları ve hedefleri sınar. Tarayıcı deneylerinin
yerini tutmaz.

For instructor browser QA, open a temporary Chrome profile with
`--remote-debugging-address=127.0.0.1 --remote-debugging-port=9343`
and a distinct `--user-data-dir`, then run
`node scripts/check-submit-trace-browser.mjs` from the repository root.
It opens its own local server and checks both languages.
