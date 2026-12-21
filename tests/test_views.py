"""S1 ve sonraki senaryoların görünüm (view) testleri."""


def test_s1_page_heading(client):
    response = client.get("/")

    assert response.status_code == 200
    assert "Öğrenci Sorgulama" in response.content.decode("utf-8")


def test_s1_initial_page_elements(client):
    response = client.get("/")
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert 'id="student-no"' in html
    assert 'name="student_no"' in html
    assert 'type="text"' in html
    assert "required" not in html
    assert 'id="search-button"' in html
    assert 'id="search-message"' in html
    assert "Öğrenci numarası giriniz." in html
    assert 'id="student-result"' not in html

def test_s2_valid_student_search_renders_result_card(client):
    response = client.get("/", {"student_no": "20260001"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci bulundu." in html
    assert 'id="student-result"' in html
    assert "20260001" in html
    assert "Ada Deniz" in html

def test_s3_second_student_search_renders_ege_kaya(client):
    response = client.get("/", {"student_no": "20260002"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci bulundu." in html
    assert 'id="student-result"' in html
    assert "20260002" in html
    assert "Ege Kaya" in html
    assert "Ada Deniz" not in html

def test_s4_unknown_student_search_shows_not_found_without_card(client):
    response = client.get("/", {"student_no": "99999999"})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci bulunamadı." in html
    assert 'id="student-result"' not in html

def test_s6_empty_query_shows_prompt_without_result_card(client):
    response = client.get("/", {"student_no": ""})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci numarası giriniz." in html
    assert 'id="student-result"' not in html

def test_e1_search_with_surrounding_spaces_finds_student(client):
    response = client.get("/", {"student_no": "  20260001  "})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci bulundu." in html
    assert "20260001" in html
    assert "Ada Deniz" in html


def test_e1_search_with_only_spaces_shows_prompt(client):
    response = client.get("/", {"student_no": "   "})
    html = response.content.decode("utf-8")

    assert response.status_code == 200
    assert "Öğrenci numarası giriniz." in html
    assert 'id="student-result"' not in html