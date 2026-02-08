"""冒泡排序实现"""


def bubble_sort(arr):
    """
    对列表进行冒泡排序（原地排序，升序）。

    算法思路：重复遍历列表，比较相邻元素，若前者大于后者则交换，
    这样每轮遍历后最大元素会“冒泡”到末尾。

    Args:
        arr: 待排序的列表（会被原地修改）

    Returns:
        排序后的列表（即原列表的引用）
    """
    n = len(arr)
    for i in range(n):
        # 标记本轮是否发生交换，用于提前结束
        swapped = False
        for j in range(0, n - 1 - i):
            if arr[j] > arr[j + 1]:
                arr[j], arr[j + 1] = arr[j + 1], arr[j]
                swapped = True
        if not swapped:
            break
    return arr


if __name__ == "__main__":
    # 简单测试
    test_list = [64, 34, 25, 12, 22, 11, 90]
    print("排序前:", test_list)
    bubble_sort(test_list)
    print("排序后:", test_list)
