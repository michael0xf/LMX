package main

import (
	"errors"
	"fmt"

	lmx "github.com/michael0xf/LMX/lmx-dev/libraries/api/bindings/go"
)

func must[T any](v T, err error) T {
	if err != nil {
		panic(err)
	}
	return v
}

func main() {
	c := must(lmx.Open())
	defer c.Close()
	doc := must(c.Read("pages: 41\n"))
	defer doc.Close()
	n := must(doc.Get("pages"))
	defer n.Close()
	if err := doc.PutLong("pages", must(n.AsLong())+1); err != nil {
		panic(err)
	}
	out := must(doc.Dump())
	if out != "pages: 42" {
		panic(out)
	}
	_, err := c.Request("message:\n    id: \"go\"\n    expression:\n" +
		"        invoke:\n            method: \"tools/list\"\n")
	var failure *lmx.Error
	if !errors.As(err, &failure) || failure.Code != 12 {
		panic(fmt.Sprintf("expected LMX_UNAVAILABLE, got %v", err))
	}
	fmt.Println(out)
}
