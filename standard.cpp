#include <algorithm>
#include <cstdint>
#include <iostream>
#include <vector>

static const int64_t kMod = 1000000007LL;

/**
 * @brief Stores factorials modulo kMod and extends the table on demand.
 */
class FactorialTable {
public:
    /**
     * @brief Ensures factorials up to maximumValue are precomputed.
     *
     * @param maximumValue The largest value for which factorial is needed.
     */
    void ensureSize(int maximumValue) {
        if (maximumValue < 0) {
            return;
        }
        if (static_cast<int>(factorials.size()) > maximumValue) {
            return;
        }
        int previousMaximum = static_cast<int>(factorials.size()) - 1;
        factorials.resize(maximumValue + 1);
        for (int currentValue = previousMaximum + 1; currentValue <= maximumValue; currentValue++) {
            factorials[currentValue] = factorials[currentValue - 1] * currentValue % kMod;
        }
    }

    /**
     * @brief Returns value! modulo kMod.
     *
     * @param value A non-negative integer.
     * @return The factorial of value modulo kMod.
     */
    int64_t getFactorial(int value) const {
        return factorials[value];
    }

    /**
     * @brief Constructs a factorial table with factorial(0) = 1.
     */
    FactorialTable() : factorials(1, 1) {}

private:
    std::vector<int64_t> factorials;
};

/**
 * @brief Multiplies two values modulo kMod.
 *
 * @param leftValue The first factor.
 * @param rightValue The second factor.
 * @return (leftValue * rightValue) modulo kMod.
 */
static int64_t multiplyModulo(int64_t leftValue, int64_t rightValue) {
    return (leftValue % kMod) * (rightValue % kMod) % kMod;
}

/**
 * @brief Reads input, solves each test case, and prints results.
 *
 * @return 0 on successful execution.
 */
int main() {
    std::ios::sync_with_stdio(false);
    std::cin.tie(nullptr);

    int testCaseCount = 0;
    std::cin >> testCaseCount;

    FactorialTable factorialTable;

    for (int testCaseIndex = 0; testCaseIndex < testCaseCount; testCaseIndex++) {
        int checkpointCount = 0;
        std::cin >> checkpointCount;

        int totalValueCount = 2 * checkpointCount;
        std::vector<int64_t> sortedValues(totalValueCount);

        for (int valueIndex = 0; valueIndex < totalValueCount; valueIndex++) {
            std::cin >> sortedValues[valueIndex];
        }
        std::sort(sortedValues.begin(), sortedValues.end());

        int leftHalfLastIndex = checkpointCount - 1;
        int rightHalfFirstIndex = checkpointCount;
        int lastIndex = totalValueCount - 1;

        int64_t minEnergy = (sortedValues[leftHalfLastIndex] - sortedValues[0]) +
                            (sortedValues[lastIndex] - sortedValues[rightHalfFirstIndex]);

        factorialTable.ensureSize(totalValueCount);

        int64_t baseWays = 1;
        int runStartIndex = 0;
        while (runStartIndex < totalValueCount) {
            int runEndIndex = runStartIndex;
            while (runEndIndex < totalValueCount && sortedValues[runEndIndex] == sortedValues[runStartIndex]) {
                runEndIndex++;
            }
            int multiplicity = runEndIndex - runStartIndex;
            baseWays = multiplyModulo(baseWays, factorialTable.getFactorial(multiplicity));
            runStartIndex = runEndIndex;
        }

        int64_t patterns = 0;

        if (sortedValues[0] == sortedValues[lastIndex]) {
            patterns = 1;
        } else if (sortedValues[rightHalfFirstIndex] > sortedValues[leftHalfLastIndex]) {
            int64_t lowDirections = (sortedValues[0] == sortedValues[leftHalfLastIndex]) ? 1 : 2;
            int64_t highDirections = (sortedValues[rightHalfFirstIndex] == sortedValues[lastIndex]) ? 1 : 2;
            patterns = multiplyModulo(2, multiplyModulo(lowDirections, highDirections));
        } else {
            int64_t boundaryValue = sortedValues[leftHalfLastIndex];

            int lowerBoundIndex = static_cast<int>(
                std::lower_bound(sortedValues.begin(), sortedValues.end(), boundaryValue) - sortedValues.begin()
            );
            int upperBoundIndex = static_cast<int>(
                std::upper_bound(sortedValues.begin(), sortedValues.end(), boundaryValue) - sortedValues.begin()
            );

            int countLessThanBoundary = lowerBoundIndex;
            int countEqualToBoundary = upperBoundIndex - lowerBoundIndex;
            int countGreaterThanBoundary = totalValueCount - upperBoundIndex;

            int64_t lowDirections = (countLessThanBoundary == 0) ? 1 : 2;
            int64_t highDirections = (countGreaterThanBoundary == 0) ? 1 : 2;

            patterns = multiplyModulo(2, multiplyModulo(lowDirections, highDirections));

            bool extraFamilyExists = (countEqualToBoundary >= checkpointCount) &&
                                     (countLessThanBoundary > 0) &&
                                     (countGreaterThanBoundary > 0);
            if (extraFamilyExists) {
                patterns = (patterns + 4) % kMod;
            }
        }

        int64_t ways = multiplyModulo(patterns, baseWays);
        std::cout << minEnergy << " " << ways << "\n";
    }

    return 0;
}