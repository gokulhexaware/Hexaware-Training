Day 18 - Set 3: Defect Reproduction and Fix

Defect:
The discount service was applying the coupon discount twice when both coupon and loyalty discounts were used.

Reproduction:
The original price was ₹10,000.
Coupon discount was 20%.
Loyalty discount was 10%.
The expected combined discount was 25% after applying the maximum discount limit.
The expected final price was ₹7,500.
The defective implementation returned ₹5,000 because it deducted the coupon discount twice.

Fix:
The corrected implementation calculates the combined discount only once.
It applies a maximum discount limit of 25%.
It validates the price and discount inputs before calculating the final amount.

Automated Testing:
Pytest is used to test individual discount conditions.
Parameterized tests check different discount combinations.
Boundary tests check the maximum discount limit.
pytest.raises checks invalid inputs.
An autouse fixture clears the shared redemption log before and after every test.

Manual Testing:
Manual testing can help check the discount calculation through the application interface.
It is useful for checking the complete user journey and displayed price.
However, repeating many combinations manually takes time and can lead to mistakes.

Automated Testing:
Automated tests can check many discount combinations quickly.
They can be executed whenever the discount logic changes.
They also help ensure that the previous defect does not return.

Performance Testing:
Performance testing can be used to check how the discount service behaves when processing a large number of discount calculations.
It can identify slow calculations and performance problems under heavy usage.

Conclusion:
The defect was reproduced using a failing test.
After correcting the discount calculation, the test suite verifies the expected result and checks important boundary and invalid input cases.