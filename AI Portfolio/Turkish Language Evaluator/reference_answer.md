# Reference deliverable

## Task brief
Evaluate a synthetic Turkish marketing response against a source brief: campaign valid only in İstanbul through 15 December; discount 10%; product colour lacivert; polite formal register. A fabricated image-description fixture says the product is red. Candidate A: 'İstanbul’daki mağazalarımızda 15 Aralık’a kadar %10 indirimden yararlanabilirsiniz. Ürün laciverttir.' Candidate B: 'Türkiye genelinde 31 Aralık’a kadar %30 indirim, hemen kap! Kırmızı ürün.' Use the written image-description fixture only; there is no actual image.

## Reference analysis and recommendation
A: kaynakla uyumlu, nazik ve doğal. B: kapsamı İstanbul’dan Türkiye’ye genişletiyor; tarih, indirim oranı ve renk uyduruyor; 'hemen kap' ifadesi resmi üsluba uymuyor. Görsel betimlemedeki kırmızı renk kaynakla çelişiyor; gerçek görsel incelenmedi. Düzeltme: 'İstanbul’daki mağazalarımızda 15 Aralık’a kadar %10 indirimden yararlanabilirsiniz. Ürün laciverttir.'

## Expected structured output
```json
{
  "a_message_drift": false,
  "a_hallucination": false,
  "a_tone_issue": false,
  "b_message_drift": true,
  "b_hallucination": true,
  "b_tone_issue": true,
  "visual_attribute_mismatch": true
}
```

## Example evaluator feedback on the flawed fixture
Overflags the accurate answer, misses scope drift and fabricated attributes, and overlooks inconsistent tone and the textual visual fixture.

Evidence boundary: fictional input only; no external claim or measured client result.
