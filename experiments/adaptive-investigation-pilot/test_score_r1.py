import copy
import unittest
from score_r1 import evaluate


def fixture():
    task = dict(task_id='synthetic-1', corpus_version='fake-corpus', index_version='fake-index', model='fake-model', effort='fake-effort', writer='same-chat')
    run = dict(task, finished=True, stop_reason='budget', output_size=10, receipts=[dict(sequence=1, operation='read', status='complete', retry=False, returned_bytes=100, cumulative_calls=1, cumulative_bytes=100)])
    task.update(caps=dict(search=2, preview=2, read=2, metadata=2, retry=1, total=3, returned_bytes=300, output_size=20), output_unit='words', criterion_ids=['c1','c2'], excluded={}, arms={'ordinary':copy.deepcopy(run),'adaptive':copy.deepcopy(run)}, verdicts={'ordinary':{'c1':'full','c2':'absent'},'adaptive':{'c1':'full','c2':'partial'}})
    return dict(schema=1, labels_revealed_after_freeze=True, tasks=[task])


class TestScoring(unittest.TestCase):
    def test_paired_score(self):
        r=evaluate(fixture())
        self.assertEqual(r['aggregate']['mean_delta_pp'],25)
        self.assertEqual(r['compliant_scored_pairs'],1)

    def test_unknown_bytes(self):
        x=fixture(); row=x['tasks'][0]['arms']['adaptive']['receipts'][0]; row.update(returned_bytes=None,cumulative_bytes=None)
        self.assertEqual(evaluate(x)['compliant_scored_pairs'],0)

    def test_failed_retry_counts(self):
        x=fixture(); run=x['tasks'][0]['arms']['adaptive']; run['receipts'].append(dict(sequence=2,operation='read',status='failed',retry=True,returned_bytes=0,cumulative_calls=2,cumulative_bytes=100)); x['tasks'][0]['caps']['retry']=0
        self.assertIn('cap exceeded: retry',evaluate(x)['tasks'][0]['arms']['adaptive']['issues'])

    def test_repeated_bytes_count(self):
        x=fixture(); run=x['tasks'][0]['arms']['adaptive']; run['receipts'].append(dict(sequence=2,operation='read',status='complete',retry=False,returned_bytes=100,cumulative_calls=2,cumulative_bytes=200)); x['tasks'][0]['caps']['returned_bytes']=150
        self.assertEqual(evaluate(x)['other_pairs'],1)

    def test_wrong_cumulative(self):
        x=fixture(); x['tasks'][0]['arms']['adaptive']['receipts'][0]['cumulative_bytes']=0
        with self.assertRaises(ValueError): evaluate(x)

    def test_missing_arm(self):
        x=fixture(); x['tasks'][0]['arms']['ordinary']=None; x['tasks'][0]['verdicts']=None
        self.assertIsNone(evaluate(x)['aggregate'])

    def test_exclusion(self):
        x=fixture(); x['tasks'][0]['excluded']={'c2':'ambiguous'}
        self.assertEqual(evaluate(x)['aggregate']['ties'],1)

    def test_unknown_verdict(self):
        x=fixture(); x['tasks'][0]['verdicts']['ordinary']['c2']='unknown'
        with self.assertRaises(ValueError): evaluate(x)

    def test_unfrozen(self):
        x=fixture(); x['labels_revealed_after_freeze']=False
        with self.assertRaises(ValueError): evaluate(x)

    def test_model_mismatch(self):
        x=fixture(); x['tasks'][0]['arms']['adaptive']['model']='different'
        self.assertEqual(evaluate(x)['compliant_scored_pairs'],0)

    def test_equal_topic_weights(self):
        x=fixture(); t=copy.deepcopy(x['tasks'][0]); t['task_id']='synthetic-2'
        for r in t['arms'].values(): r['task_id']='synthetic-2'
        t['criterion_ids']=['c'+str(i) for i in range(10)]; t['verdicts']={k:{i:'full' for i in t['criterion_ids']} for k in t['arms']}; x['tasks'].append(t)
        self.assertEqual(evaluate(x)['aggregate']['mean_delta_pp'],12.5)

    def test_unapproved_cap(self):
        x=fixture(); x['tasks'][0]['caps']['total']=None
        with self.assertRaises(ValueError): evaluate(x)


if __name__=='__main__': unittest.main()
