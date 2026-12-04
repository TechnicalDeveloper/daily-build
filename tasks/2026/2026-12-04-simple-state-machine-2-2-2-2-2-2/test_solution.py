import unittest
from solution import StateMachine


class TestStateMachine(unittest.TestCase):
    def setUp(self):
        self.states = ['locked', 'unlocked']
        self.transitions = {
            ('locked', 'coin'): 'unlocked',
            ('unlocked', 'push'): 'locked',
        }
        self.machine = StateMachine(self.states, 'locked', self.transitions)

    def test_initial_state(self):
        self.assertEqual(self.machine.state, 'locked')

    def test_valid_transition(self):
        result = self.machine.send('coin')
        self.assertEqual(result, 'unlocked')
        self.assertEqual(self.machine.state, 'unlocked')

    def test_sequence_of_transitions(self):
        self.machine.send('coin')
        self.machine.send('push')
        self.assertEqual(self.machine.state, 'locked')

    def test_invalid_event_raises(self):
        with self.assertRaises(ValueError):
            self.machine.send('push')

    def test_unknown_event_raises(self):
        with self.assertRaises(ValueError):
            self.machine.send('ticket')

    def test_state_unchanged_after_invalid_event(self):
        with self.assertRaises(ValueError):
            self.machine.send('push')
        self.assertEqual(self.machine.state, 'locked')

    def test_invalid_initial_state_raises(self):
        with self.assertRaises(ValueError):
            StateMachine(self.states, 'open', self.transitions)

    def test_invalid_transition_source_raises(self):
        bad = {('open', 'close'): 'locked'}
        with self.assertRaises(ValueError):
            StateMachine(self.states, 'locked', bad)

    def test_invalid_transition_target_raises(self):
        bad = {('locked', 'coin'): 'open'}
        with self.assertRaises(ValueError):
            StateMachine(self.states, 'locked', bad)


if __name__ == '__main__':
    unittest.main()
