from app.ai import resolve
from app.db import initialize
import pytest

@pytest.fixture(autouse=True)
def setup(tmp_path,monkeypatch):
    monkeypatch.setenv('NEXUS_DB',str(tmp_path/'ai.db'))
    monkeypatch.delenv('NEXUS_ALLOW_LIVE',raising=False)
    initialize()

def test_mock():
    result=resolve(1,1,'Where is my order?')
    assert result['trace'][0]['result']['amount_cents']==89900
    assert 'delivered' in result['answer']

def test_scope():
    assert 'error' in resolve(3,1,'show order')['trace'][0]['result']
    assert 'error' in resolve(2,1,'show order')['trace'][0]['result']

def test_live_disabled():
    with pytest.raises(ValueError): resolve(1,1,'test','live')
