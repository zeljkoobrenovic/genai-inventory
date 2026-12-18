"""Regression checks for preserving gateway evidence during inventory refreshes."""
import copy
import io
import json
import tempfile
import unittest
from contextlib import redirect_stdout
from pathlib import Path
from unittest.mock import patch

import merge_updates


class GatewayMergeTests(unittest.TestCase):
    def test_partial_capability_update_retains_prior_evidence(self):
        target = {
            'sources': [{'id': 'launch', 'url': 'https://example.com/launch'}, 'S1'],
            'capabilities': {'identity': {'status': 'preview', 'edition': 'Enterprise',
                                          'notes': 'Preview scope', 'source_ids': ['launch']}}
        }
        changes = {
            'sources': [{'id': 'release', 'url': 'https://example.com/release'}],
            'capabilities': {'identity': {'status': 'available', 'source_ids': ['release']}}
        }
        merge_updates.merge_fields(target, changes)
        self.assertEqual(len(target['sources']), 3)
        self.assertEqual(target['capabilities']['identity']['edition'], 'Enterprise')
        self.assertEqual(target['capabilities']['identity']['status'], 'available')
        once = copy.deepcopy(target)
        merge_updates.merge_fields(target, changes)
        self.assertEqual(target, once)

    def test_gateway_file_is_merged_by_id_with_sources_and_milestones(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            data = root / 'data'
            results = root / 'results'
            data.mkdir()
            results.mkdir()
            def write(path, value):
                path.write_text(json.dumps(value))
            write(data / 'data.json', {'frontier_labs': []})
            write(data / 'tools-timeline.json', {'milestones': []})
            write(data / 'ai-gateways.json', {'options': [
                {'id': 'existing', 'name': 'Old name', 'notes': 'Keep this',
                 'sources': [{'id': 'old', 'url': 'https://example.com/old'}]}
            ]})
            write(results / 'ai-gateways.json', {
                'option_updates': [{'id': 'existing', 'changes': {'name': 'New name',
                    'sources': [{'id': 'new', 'url': 'https://example.com/new'}]}}],
                'option_additions': [{'id': 'added', 'name': 'Added', 'category': 'dedicated_gateway',
                    'sources': [{'id': 'docs', 'url': 'https://example.com/docs'}]}],
                'timeline_additions': [{'domain': 'ai_gateways', 'category': 'dedicated_gateway',
                    'date': '2026-12-18', 'name': 'Gateway launch'}]
            })
            with patch.object(merge_updates, 'REPO', str(data) + '/'), \
                 patch('sys.argv', ['merge_updates.py', str(results), '2026-12-18']), \
                 redirect_stdout(io.StringIO()) as output:
                merge_updates.main()
                first = (data / 'ai-gateways.json').read_text()
                merge_updates.main()
            self.assertNotIn('!!', output.getvalue())
            self.assertEqual((data / 'ai-gateways.json').read_text(), first)
            options = json.loads(first)['options']
            self.assertEqual(options[0]['name'], 'New name')
            self.assertEqual(options[0]['notes'], 'Keep this')
            self.assertEqual(len(options[0]['sources']), 2)
            self.assertEqual(options[1]['sources'][0]['id'], 'docs')
            timeline = json.loads((data / 'tools-timeline.json').read_text())
            self.assertEqual(len(timeline['milestones']), 1)


if __name__ == '__main__':
    unittest.main()
