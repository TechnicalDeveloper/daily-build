import unittest

from solution import StateMachine


class TestStateMachine(unittest.TestCase):
    def setUp(self):
        self.states = {'idle', 'running', 'done'}
        self.transitions = {
            ('idle', 'start'): 'running',
            ('running', 'stop'): 'done',
        }

    def test_initial_state_is_used(self):
        machine = StateMachine(self.states, 'idle', self.transitions)
        self.assertEqual(machine.state, 'idle')

    def test_send_event_transitions_and_returns_new_state(self):
        machine = StateMachine(self.states, 'idle', self.transitions)
        new_state = machine.send('start')
        self.assertEqual(new_state, 'running')
        self.assertEqual(machine.state, 'running')

    def test_send_event_with_no_transition_raises_value_error(self):
        machine = StateMachine(self.states, 'idle', self.transitions)
        with self.assertRaises(ValueError):
            machine.send('stop')

    def test_destination_state_must_be_valid(self):
        bad_transitions = {
            ('idle', 'start'): 'unknown',
        }
        with self.assertRaises(ValueError):
            StateMachine(self.states, 'idle', bad_transitions)

    def test_source_state_must_be_valid(self):
        bad_transitions = {
            ('unknown', 'start'): 'running',
        }
        with self.assertRaises(ValueError):
            StateMachine(self.states, 'idle', bad_transitions)

    def test_initial_state_must_be_valid(self):
        with self.assertRaises(ValueError):
            StateMachine(self.states, 'unknown', self.transitions)

    def test_reset_returns_to_initial_state(self):
        machine = StateMachine(self.states, 'idle', self.transitions)
        machine.send('start')
        machine.reset()
        self.assertEqual(machine.state, 'idle')


if __name__ == '__main__':
    unittest.main()
