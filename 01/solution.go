package main

import (
	"fmt"
	"os"
	"sort"
	"strconv"
	"strings"
)

func solution() {
	iB, err := os.ReadFile("input.txt")
	if err != nil {
		panic(err)
	}
	data := strings.Fields(string(iB))

	seen := make(map[string]int)
	for _, v := range data {
		if _, exists := seen[v]; !exists {
			seen[v] = 1
		} else {
			seen[v] += 1
		}
	}

	keys := make([]string, 0, len(seen))

	for k := range seen {
		keys = append(keys, k)
	}

	// step 1
	// sort.SliceStable(keys, func(i, j int) bool {
	// 	return seen[keys[i]] > seen[keys[j]]
	// })

	// step 2
	sort.SliceStable(keys, func(i, j int) bool {
		return seen[keys[i]] < seen[keys[j]]
	})

	var result []int

	for i := range keys {
		num, err := strconv.Atoi(keys[i])
		if err != nil {
			panic(err)
		}
		result = append(result, num)
	}

	fmt.Println(result[0] * result[1] * result[2])
}

func main() {
	solution()
}
