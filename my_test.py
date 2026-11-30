from max_even_squared import max_even_squared   #import the function to be tested

def test_regular_case():                                
    assert max_even_squared([1, 2, 3, 4]) == 16            

def test_no_even_numbers():
    try:
        max_even_squared([1, 3, 5])
        assert False, "Expected an exception but none was raised"
    except ValueError as e:
        assert "no even numbers found" in str(e)

# complete the following test methods
def test_not_a_list():
    assert max_even_squared("not a list") != list, "the input is not a list"

def test_non_integer_in_list():
    assert max_even_squared([1, 2, "three", 4]) ==  [i**2 for i in [2, 4]], "the output should be the square of the even integers in the list"

def test_empty_list():
    assert max_even_squared([]) == [], "the input list is empty, so the output should also be an empty list"
