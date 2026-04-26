from enum import Enum


class QueueName(str, Enum):
    high_prio_fast = 'high_prio_fast'
    high_prio_slow = 'high_prio_slow'

    mid_prio_fast = 'mid_prio_fast'
    mid_prio_slow = 'mid_prio_slow'

    low_prio_fast = 'low_prio_fast'
    low_prio_slow = 'low_prio_slow'
