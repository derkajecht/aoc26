package main

import (
	"fmt"
	"os"
	"strings"
)

func cleanInput() (string, error) {
	iB, err := os.ReadFile("input.txt")
	if err != nil {
		return "", err
	}

	data := string(iB)
	data = strings.ToLower(strings.TrimSpace(data))

	return data, nil
}

func p1() int {

	data, err := cleanInput()
	if err != nil {
		panic(err)
	}

	waypoints := []string{"r", "o", "y", "g", "b", "v"}

	step_count := 1
	cur_pos := 1
	i := 0

	fmt.Println(len(data))

	for i < len(data) {
		target := string(data[i])

		for {

			step_count += 1
			cur_pos = (cur_pos + 1) % len(waypoints)

			if waypoints[cur_pos] == target {
				break
			}
		}
		i++
	}

	// part 1 = 3225
	return step_count

}

func p2() int {
	data, err := cleanInput()
	if err != nil {
		panic(err)
	}

	result := 6*len(data) - 5

	// part 2 = 5455
	return result
}

func main() {
	fmt.Println(p1())
	fmt.Println(p2())
}
