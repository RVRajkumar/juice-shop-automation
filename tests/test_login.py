def test_login(driver):
    assert "http://localhost:3000/" in driver.current_url

