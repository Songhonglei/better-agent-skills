"""Offline contract checks. All IDs are synthetic."""
import importlib.util
from pathlib import Path
from types import SimpleNamespace
from uuid import UUID
import pytest

path=Path(__file__).resolve().parents[1]/'skills/multica-squad-load-balancer/scripts/squad_balance.py'
spec=importlib.util.spec_from_file_location("balance",path)
m=importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
W,I,A,L,S,C,X,Y,K=[str(UUID(int=i)) for i in range(1,10)]
def chain(status='failed',source='direct_human'):
    base=dict(workspace_id=W,issue_id=I,agent_id=A,trigger_comment_id=C)
    original=dict(base,id=X,status=status,attribution=dict(source='delegation',delegated_from_task_id=L))
    retry=dict(base,id=Y,status='running',attribution=dict(source=source,precise=True,rerun_of_task_id=X))
    return [retry,original,dict(id=L)]

def verify(rows):
    return m.delegation_chain(rows[0],rows,{'workspaceId':W,'squadId':S},I,A)

@pytest.mark.parametrize('status',['failed','interrupted','timed_out'])
def test_lineage(status):
    rows=chain(status)
    assert verify(rows)==(rows[-1],rows[:2])
    rows[0]['attribution']=dict(source='delegation',retry_of_task_id=X,delegated_from_task_id=L)
    assert verify(rows)==(rows[-1],rows[:2])

@pytest.mark.parametrize('status',['cancelled','completed','running','deferred'])
def test_reject_unsafe_retry(status):
    with pytest.raises(m.BalanceError):verify(chain(status))
def test_unrelated_comment():
    rows=chain()
    rows[0]['trigger_comment_id']=K
    with pytest.raises(m.BalanceError):verify(rows)
def test_skill_resolution_and_brief():
    args=SimpleNamespace(required_skill=['Example'],required_skill_id=[])
    cli=SimpleNamespace(call=lambda *a:[dict(id=K,slug='example')])
    assert m.skill_ids(cli,args)==[K]
    cli.call=lambda *a:[dict(id=K,slug='example'),dict(id=W,name='Example')]
    with pytest.raises(m.BalanceError): m.skill_ids(cli,args)
    result=dict(action='verified',workerTaskRunId=Y,originalWorkerTaskRunId=X)
    assert m.brief(result)==result
