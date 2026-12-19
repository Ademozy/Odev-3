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