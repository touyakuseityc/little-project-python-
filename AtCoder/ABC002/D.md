# ABC002 D

## 最初的思路

最开始想的是，先把有关系的每组数据两两连接起来，然后观察结果。

从两个人的关系开始判断：能不能让每一个数字都指向剩余的所有数字？

遍历完一遍之后，如果存在满足条件的组合，就继续考虑三个人的关系；如果不存在，就输出上一个人数。

最初打算创建一个 `set`，把所有有关系的人放进去，然后从中选出 n 个人创建一个 `list`，再在这个 list 里面两两检查，判断关系是否存在于最开始的 `numbers` 中。

## 第一次优化

后来发现其实没必要使用 `set` 去重。

因为题目已经给出了总人数 N，所以直接生成 `1 ~ N` 的 list，在这个范围内寻找就可以了。即使某个人没有任何关系，也不能因此忽略这个人。

## 关系判断的问题

在检查 list 中每两个人的关系时，发现了一个问题：

`[1, 2]` 可以找到，但是 `[2, 1]` 找不到。

因为最开始存储关系时，两个数字的顺序可能不同。

所以想到每次查找之前先使用 `sorted()` 排序，保证关系始终按照从小到大的顺序存储和比较。

## 如何遍历所有可能的组合？

这是整个问题中最麻烦的部分。

既要不断改变选择的人数，又要保证每一种可能的组合都能被遍历到。

虽然可能存在更好的方法，但当时想到的是最直接的暴力枚举。

最后想到使用二进制的 `0` 和 `1` 表示一个人是否被选中：

- `1`：选择这个人。
- `0`：不选择这个人。

N 个人就有 \(2^N\) 种可能。

那么只需要从 0 开始，不断加 1，直到遍历完所有情况即可。

每次得到一个组合后，检查其中的人是否两两都有关系。如果合法，就和之前记录的最大人数比较，并实时更新答案。

# ABC002 D

## Initial Approach

My initial idea was to connect every pair of people who knew each other and then examine the results.

I wanted to start by checking pairs of people: could every person in a group be connected to all the other people in that group?

After checking all pairs, if a valid group existed, I would move on to checking groups of three. If no valid group could be found, I would output the previous group size.

At first, I planned to create a `set` containing everyone who had at least one relationship. Then, I would select n people from it, create a `list`, and check every pair in that list to see whether their relationship existed in the original `numbers`.

## First Optimization

Later, I realized that using a `set` was unnecessary.

Since the total number of people N was already given in the problem, I could simply generate a list containing all numbers from `1` to `N` and search within it.

This also ensures that people with no relationships are not accidentally excluded.

## A Problem with Checking Relationships

When checking the relationships between every pair of people in the list, I encountered a problem:

I could find `[1, 2]`, but not `[2, 1]`.

This happened because the order of the two numbers in the original relationship data was not always the same.

To solve this, I decided to use `sorted()` before each lookup, ensuring that every pair was stored and compared in ascending order.

## How to Enumerate All Possible Groups?

This was the most difficult part of the problem.

I needed to change the number of selected people while also making sure that every possible combination was examined.

There might be a more efficient approach, but I wanted to start with the simplest method: brute force.

Eventually, I came up with the idea of using binary numbers, where `0` and `1` represent whether a person is selected:

- `1`: The person is selected.
- `0`: The person is not selected.

With N people, there are \(2^N\) possible combinations.

Therefore, I only needed to start from 0 and keep adding 1 until all possible combinations had been examined.

For each combination, I checked whether every pair of selected people knew each other. If the combination was valid, I compared its size with the current maximum and updated the answer if necessary.