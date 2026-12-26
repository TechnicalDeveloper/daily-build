import unittest
from solution import StateMachine

class TestStateMachine(unittest.TestCase):
    def test_initial_state(self):
        sm = StateMachine('locked')
        self.assertEqual(sm.state, 'locked')

    def test_valid_transition(self):
        sm = StateMachine('locked')
        sm.add_transition('locked', 'coin', 'unlocked')
        result = sm.trigger('coin')
        self.assertEqual(result, 'unlocked')
        self.assertEqual(sm.state, 'unlocked')

    def test_invalid_event_raises(self):
        sm = StateMachine('locked')
        sm.add_transition('locked', 'coin', 'unlocked')
        with self.assertRaises(ValueError):
            sm.trigger('push')

    def test_multiple_transitions(self):
        sm = StateMachine('locked')
        sm.add_transition('locked', 'coin', 'unlocked')
        sm.add_transition('unlocked', 'push', 'locked')
        sm.trigger('coin')
        self.assertEqual(sm.state, 'unlocked')
        sm.trigger('push')
        self.assertEqual(sm.state, 'locked')

    def test_no_side_effect_on_invalid_event(self):
        sm = StateMachine('locked')
        sm.add_transition('locked', 'coin', 'unlocked')
        with self.assertRaises(ValueError):
            sm.trigger('push')
        self.assertEqual(sm.state, 'locked')
