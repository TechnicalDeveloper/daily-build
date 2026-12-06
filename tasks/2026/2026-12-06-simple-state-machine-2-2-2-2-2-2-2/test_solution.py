import unittest
from solution import StateMachine

class TestStateMachine(unittest.TestCase):
    def setUp(self):
        self.states = ['locked', 'unlocked']
        self.transitions = {
            ('locked', 'coin'): 'unlocked',
            ('unlocked', 'push'): 'locked'
        }

    def test_initial_state(self):
        sm = StateMachine(self.states, 'locked', self.transitions)
        self.assertEqual(sm.get_state(), 'locked')

    def test_valid_transition(self):
        sm = StateMachine(self.states, 'locked', self.transitions)
        sm.transition('coin')
        self.assertEqual(sm.get_state(), 'unlocked')
        sm.transition('push')
        self.assertEqual(sm.get_state(), 'locked')

    def test_invalid_transition_raises(self):
        sm = StateMachine(self.states, 'locked', self.transitions)
        with self.assertRaises(ValueError):
            sm.transition('push')

    def test_unknown_event_raises(self):
        sm = StateMachine(self.states, 'locked', self.transitions)
        with self.assertRaises(ValueError):
            sm.transition('unknown')

    def test_reset(self):
        sm = StateMachine(self.states, 'locked', self.transitions)
        sm.transition('coin')
        sm.reset()
        self.assertEqual(sm.get_state(), 'locked')

    def test_invalid_initial_state(self):
        with self.assertRaises(ValueError):
            StateMachine(self.states, 'invalid', self.transitions)

if __name__ == '__main__':
    unittest.main()
