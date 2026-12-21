# Rapor Tabloları

Köşeli parantezli alanlar gerçek çalışma sonuçları ve GitHub bağlantılarıyla
doldurulmalıdır. Aşağıdaki örnek satırlar yapılmış bir çalışmayı temsil etmez.

Grup numarası: [Grup]  
Public GitHub deposu: [Tam depo adresi]  
Ortam: [Python, paketler ve tarayıcı sürümleri]  
Son test komutu: [Çalıştırılan komut]

Teslim edilen kod ve testler, GitHub'daki projeyle uyumlu olmalıdır.

## 1. Senaryolar, testler ve son durum

S1 ve E1 satırları örnek yazım içerir. Aynı senaryoyu doğrulayan birden fazla test
aynı satırda gösterilebilir. S1 satırında grubun eklediği testler belirtilir.

| Senaryo | Beklenen sonuç | Test adı / araç | Sonuç |
|---|---|---|---|
| S1 | İlk açılışta başlık, form ve yönlendirme mesajı var; sonuç kartı yok | test_s1_page_heading, test_s1_initial_page_elements (pytest-django), test_s1_initial_page_renders_form_and_prompt_without_result_card (Selenium) | PASSED — Sayfa 200 döndü, form ve "Öğrenci numarası giriniz." göründü, kart DOM'da yok. |
| S2 | 20260001 → Ada Deniz; kayıt döner, ad ve numara kartta gösterilir | test_s2_find_first_student_by_exact_number (pytest), test_s2_valid_student_search_renders_result_card (pytest-django), test_s2_search_valid_student_displays_result_card (Selenium) | PASSED — "Öğrenci bulundu." mesajı ile 20260001 ve Ada Deniz kartta görüntülendi. |
| S3 | 20260002 → Ege Kaya; sonuç ilk kayda sabitlenmez | test_s3_find_second_student_not_hardcoded (pytest), test_s3_second_student_search_renders_ege_kaya (pytest-django) | PASSED — 20260002 için Ege Kaya döndü ve ekranda gösterildi. |
| S4 | 99999999 → None; "Öğrenci bulunamadı." görünür, kart yoktur | test_s4_unknown_student_returns_none (pytest), test_s4_unknown_student_search_shows_not_found_without_card (pytest-django), test_s4_unknown_student_displays_not_found_without_result_card (Selenium) | PASSED — "Öğrenci bulunamadı." mesajı göründü, sonuç kartı oluşturulmadı. |
| S5 | 2026 → None; numaranın bir kısmı eşleşme sayılmaz | test_s5_partial_number_returns_none (pytest) | PASSED — Kısmi numara sorgusunda None döndü. |
| S6 | Boş sorguda None döner; "Öğrenci numarası giriniz." görünür, kart yoktur | test_s6_empty_string_returns_none (pytest), test_s6_empty_query_shows_prompt_without_result_card (pytest-django) | PASSED — Yönlendirme mesajı gösterildi, kart oluşturulmadı. |
| S7 | Aynı tarayıcı akışında 20260001 → 20260002 → 99999999 sorgularında sonuç güncellenir ve son adımda kart kaldırılır | test_s7_sequential_searches_update_and_clear_result_card (Selenium) | PASSED — Sırasıyla Ada Deniz, Ege Kaya gösterildi; 99999999 sorgusunda kart kaldırıldı. |
| S8 | Sorgular kaynak kayıtları ve sıralarını değiştirmez; tekrar sorgu aynı sonucu verir (baştaki sıfır korunur) | test_s8_search_does_not_mutate_source_records_or_order (pytest) | PASSED — 02026004 başındaki sıfır korundu, STUDENTS listesi değişmedi. |
| E1 | Numaranın başındaki ve sonundaki boşluklar temizlenir; yalnızca boşluk girilirse boş sorgu gibi davranır | test_e1_trims_surrounding_whitespace_and_handles_whitespace_only (pytest), test_e1_search_with_surrounding_spaces_finds_student, test_e1_search_with_only_spaces_shows_prompt (pytest-django) | PASSED — "  20260001  " için Ada Deniz bulundu, "   " için yönlendirme mesajı gösterildi. |

## 2. İki RED–GREEN döngüsü

Grubun gerçekleştirdiği iki döngü için ilgili GitHub commit bağlantıları ve
sonuçlar yazılır. S1 ve S2 aşağıda yalnız örnek olarak kullanılmıştır.

| Senaryo | RED commit bağlantısı ve başarısızlık nedeni | GREEN commit bağlantısı ve sonuç |
|---|---|---|
| S1 — örnek | https://github.com/Ademozy/Odev-3/commit/a9ba0c78f7ef933b3184182f7282987bafff896e — Sayfada henüz "Başlangıç sayfası" yer aldığı ve arama formu ile yönlendirme mesajı bulunmadığı için test_s1_page_heading, test_s1_initial_page_elements ve Selenium testi AssertionError ile başarısız oldu. | https://github.com/Ademozy/Odev-3/commit/86ac2bb99524a75bea8dd866662a9fbd2212eb5d — students/views.py ve search.html güncellendi; 3/3 test geçti. |
| S2 — örnek | https://github.com/Ademozy/Odev-3/commit/e3f913221eac1e67b7e6c2c1b2e4e43749dfafac — find_student fonksiyonu NotImplementedError fırlattığı ve view arama parametresini işlemediği için birim, görünüm ve Selenium testleri başarısız oldu. | https://github.com/Ademozy/Odev-3/commit/49dc497eaa0caeef788dc16654cbe4db39bee6ba — — student_search.py ve students/views.py geliştirildi; 6/6 test geçti. |

## 3. Üyeler, GitHub hesapları ve katkılar

Grubun 4–5 üyesinin tamamı tabloda yer almalıdır. Somut katkı test, uygulama veya
kod incelemesiyle ilişkilendirilir. Eşli çalışmada üyelerin rolleri açıklanır.

| Ad soyad | Öğrenci numarası | GitHub kullanıcı adı | Somut katkı | Commit bağlantısı |
|---|---|---|---|---|
| Muhammet Furkan Kaplan | 240229023 | fk4pl | S4,S5,S6,S7 | https://github.com/Ademozy/Odev-3/commit/889620dfa42b10d9a7ce9ea9c666958c5ceea49a
https://github.com/Ademozy/Odev-3/commit/d580675a5c33d5d01ac7545e24fc82223288d5ac
https://github.com/Ademozy/Odev-3/commit/d8969ad62031b7491608096b57f841766ad5d282 |
| Berat Eker | 240229087 | berathendrxx | S2 RED,S2 GREEN,S3 | https://github.com/Ademozy/Odev-3/commit/e3f913221eac1e67b7e6c2c1b2e4e43749dfafac
https://github.com/Ademozy/Odev-3/commit/49dc497eaa0caeef788dc16654cbe4db39bee6ba
https://github.com/Ademozy/Odev-3/commit/a4fd90bd6b6fd18ff53ab6864a3153ffb2b5fb4a |
| Ali Can Kumru | 240229069 | lordkoyun | S8,E1 RED,E1 GREEN| https://github.com/Ademozy/Odev-3/commit/cf55d9f1f9e6a2cdb9257d7f02ecbd130ee2371f
https://github.com/Ademozy/Odev-3/commit/1463aa54fdf5bc20112241aeb86783f475b43229
https://github.com/Ademozy/Odev-3/commit/5fb5852589388772dabb013114954c83a72e9ad5 |
| Adem Özyılmaz | 240229047 | Ademozy | S1 RED,S1 GREEN,Rapor | https://github.com/Ademozy/Odev-3/commit/a9ba0c78f7ef933b3184182f7282987bafff896e
https://github.com/Ademozy/Odev-3/commit/86ac2bb99524a75bea8dd866662a9fbd2212eb5d |


![Screenshot](images/uygulama.png)
![Screenshot](images/S1_RED.png)
![Screenshot](images/S1_GREEN.png)
![Screenshot](images/toplu_test.png)




