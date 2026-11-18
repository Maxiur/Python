import pytest
from CyclicList import CyclicList, ListNode

@pytest.fixture
def sample_list():
    cl = CyclicList()
    cl.insert_tail(ListNode(10))
    cl.insert_tail(ListNode(20))
    cl.insert_tail(ListNode(30))
    return cl


def test_initial_state():
    cl = CyclicList()
    assert cl.is_empty()
    assert cl.tail is cl.dummy
    assert cl.dummy.next is cl.dummy
    assert list(cl) == []


def test_insert_head_on_empty_updates_tail():
    cl = CyclicList()
    n1 = ListNode(10)
    cl.insert_head(n1)

    assert not cl.is_empty()
    assert list(cl) == [10]
    assert cl.tail is n1
    assert n1.next is cl.dummy


def test_insert_head_and_tail_order():
    cl = CyclicList()
    cl.insert_tail(ListNode(10))
    cl.insert_head(ListNode(5))
    cl.insert_tail(ListNode(20))

    assert list(cl) == [5, 10, 20]
    assert cl.tail.val == 20
    assert cl.tail.next is cl.dummy


def test_search(sample_list):
    found = sample_list.search(20)
    assert found is not None
    assert found.val == 20
    assert sample_list.search(999) is None


def test_remove_middle_node(sample_list):
    node_20 = sample_list.search(20)
    sample_list.remove(node_20)

    assert list(sample_list) == [10, 30]
    assert sample_list.tail.val == 30
    assert node_20.next is None


def test_remove_tail_updates_tail_pointer(sample_list):
    node_30 = sample_list.search(30)
    sample_list.remove(node_30)

    assert list(sample_list) == [10, 20]
    assert sample_list.tail.val == 20
    assert sample_list.tail.next is sample_list.dummy


def test_remove_only_element_resets_to_empty():
    cl = CyclicList()
    n1 = ListNode(42)
    cl.insert_tail(n1)
    cl.remove(n1)

    assert cl.is_empty()
    assert cl.tail is cl.dummy
    assert cl.dummy.next is cl.dummy


def test_remove_dummy_or_none_is_ignored(sample_list):
    sample_list.remove(sample_list.dummy)
    sample_list.remove(None)
    sample_list.remove(ListNode(999))  # obcy węzeł spoza listy

    assert list(sample_list) == [10, 20, 30]


def test_join_two_non_empty_lists(sample_list):
    other = CyclicList()
    other.insert_tail(ListNode(40))
    other.insert_tail(ListNode(50))

    sample_list.join(other)

    assert list(sample_list) == [10, 20, 30, 40, 50]
    assert sample_list.tail.val == 50
    assert sample_list.tail.next is sample_list.dummy

    # Dawca powinien zostać czystą wydmuszką
    assert other.is_empty()
    assert other.tail is other.dummy
    assert other.dummy.next is other.dummy


def test_join_into_empty_list(sample_list):
    empty = CyclicList()
    empty.join(sample_list)

    assert list(empty) == [10, 20, 30]
    assert empty.tail.val == 30
    assert empty.tail.next is empty.dummy
    assert sample_list.is_empty()


def test_join_empty_into_non_empty(sample_list):
    empty = CyclicList()
    sample_list.join(empty)

    assert list(sample_list) == [10, 20, 30]
    assert sample_list.tail.val == 30


def test_join_with_self_does_nothing(sample_list):
    sample_list.join(sample_list)
    assert list(sample_list) == [10, 20, 30]
    assert sample_list.tail.val == 30


def test_clear(sample_list):
    sample_list.clear()
    assert sample_list.is_empty()
    assert sample_list.tail is sample_list.dummy
    assert sample_list.dummy.next is sample_list.dummy