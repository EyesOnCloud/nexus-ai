import pytest
from fastapi.testclient import TestClient
from app.main import app

@pytest.fixture
def client(tmp_path, monkeypatch):
    monkeypatch.setenv('NEXUS_DB', str(tmp_path/'test.db'))
    with TestClient(app) as c: yield c

def test_pages(client):
    assert client.get('/').status_code == 200
    assert client.get('/health').json()['status']=='healthy'
    assert len(client.get('/api/customers').json())==3
    assert client.get('/module/orders').status_code==200
    assert client.get('/api/unknown').status_code==404

def test_ticket(client):
    assert client.post('/tickets',data={'customer_id':1,'subject':'Test case'}).status_code==200
    assert any(t['subject']=='Test case' for t in client.get('/api/tickets').json())
    assert client.post('/tickets',data={'customer_id':999,'subject':'Invalid'}).status_code==404
