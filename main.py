import sys


def merge(
    PLeft: list[int],
    PRight: list[int],
    PMerge: list[int],
    PAsc: bool = True,
) -> None:
    PMerge.clear()

    LeftIndex = 0
    RightIndex = 0

    while LeftIndex < len(PLeft) and RightIndex < len(PRight):
        if PAsc:
            TakeLeft = PLeft[LeftIndex] <= PRight[RightIndex]
        else:
            TakeLeft = PLeft[LeftIndex] >= PRight[RightIndex]

        if TakeLeft:
            PMerge.append(PLeft[LeftIndex])
            LeftIndex += 1
        else:
            PMerge.append(PRight[RightIndex])
            RightIndex += 1

    PMerge.extend(PLeft[LeftIndex:])
    PMerge.extend(PRight[RightIndex:])


def mergeSort(PValues: list[int], PAsc: bool = True) -> None:
    if len(PValues) <= 1:
        return None

    MiddleIndex = len(PValues) // 2
    LeftValues = PValues[:MiddleIndex]
    RightValues = PValues[MiddleIndex:]

    mergeSort(LeftValues, PAsc)
    mergeSort(RightValues, PAsc)

    MergedValues = []
    merge(LeftValues, RightValues, MergedValues, PAsc)
    PValues[:] = MergedValues

    return None


def readValues(Filename: str) -> list[int]:
    with open(Filename, "r", encoding="UTF-8") as File:
        return [
            int(Line.strip())
            for Line in File
            if Line.strip() != ""
        ]


def main() -> None:
    print("Program starting.")

    if len(sys.argv) == 2:
        Filename = sys.argv[1]
        print(f"The filename '{Filename}' was passed via CLI.")
    else:
        Filename = input("Insert filename: ")

    Values = readValues(Filename)
    print(f"Raw '{Filename}' -> {', '.join(map(str, Values))}")

    AscendingValues = Values.copy()
    mergeSort(AscendingValues)
    print(f"Ascending '{Filename}' -> {', '.join(map(str, AscendingValues))}")

    DescendingValues = Values.copy()
    mergeSort(DescendingValues, False)
    print(f"Descending '{Filename}' -> {', '.join(map(str, DescendingValues))}")


if __name__ == "__main__":
    main()