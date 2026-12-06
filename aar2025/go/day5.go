package main

import (
	"bufio"
	"fmt"
	"os"
	"strconv"
	"strings"
)

func Hello(name string) string {
	return fmt.Sprintf("Hei %v!", name)
}

func IntToStr(s string) int {
	i, err := strconv.Atoi(s)
	if err != nil {
		fmt.Printf("%v", err)
	}
	return i
}

func isFresh(first int, last int, id int) bool {
	return first <= id && id <= last
}

func main() {
	message := Hello("Filbert")
	fmt.Println(message)

	file, err := os.Open("day5.txt")
	if err != nil {
		fmt.Printf("Error opening file: %v\n", err)
		return
	}
	defer file.Close()

	scanner := bufio.NewScanner(file)
	var ranges [][2]int

	// split into range and ids
	// range: find first and last
	// for each id: check if id in range

	for scanner.Scan() {
		line := scanner.Text()
		lineSplit := strings.Split(line, "-")
		first := IntToStr(lineSplit[0])
		last := IntToStr(lineSplit[1])
		fmt.Println(first, last)
		var rangee [2]int
		rangee[0] = first
		rangee[1] = last
		fmt.Println(ranges)
	}

}
