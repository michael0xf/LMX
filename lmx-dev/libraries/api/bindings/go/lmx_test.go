package lmx

import (
	"strings"
	"testing"
)

const request = "message:\n    id: \"go-1\"\n    limit: 7200000\n    expression:\n        invoke:\n            method: \"tools/list\"\n"

func must[T any](v T, err error) T {
	if err != nil {
		panic(err)
	}
	return v
}
func check(err error) {
	if err != nil {
		panic(err)
	}
}
func TestLoader(t *testing.T) {
	if code := LoaderCheck(); code != 0 {
		t.Fatalf("loader check returned %d", code)
	}
}

func TestABI(t *testing.T) {
	c := must(Open())
	defer func() { check(c.Close()) }()
	doc := must(c.Read("count: 0\n"))
	defer doc.Close()
	if err := c.Close(); err == nil {
		t.Fatal("expected busy while document is alive")
	}
	check(doc.PutLong("count", 1))
	if must(doc.Dump()) != "count: 1" {
		t.Fatal("round trip")
	}
	n := must(doc.Get("count"))
	if must(n.AsLong()) != 1 {
		t.Fatal("number")
	}
	copyHandle := *n
	check(n.Close())
	check(copyHandle.Close())
	if _, err := copyHandle.AsLong(); err != ErrClosed {
		t.Fatal("closed value", err)
	}
	text := must(c.Text("Привет"))
	defer text.Close()
	name := "item"
	check(doc.Append(&name, text))
	second := must(doc.Nth(name, 0))
	defer second.Close()
	if string(must(second.View())) != "Привет" {
		t.Fatal("UTF-8")
	}
	k := must(doc.Key(1))
	defer k.Close()
	if string(must(k.View())) != name {
		t.Fatal("key")
	}
	at := must(doc.At(1))
	defer at.Close()
	if must(at.Kind()) != Struct {
		t.Fatal("kind")
	}
	check(doc.Erase(1))
	if must(doc.Count()) != 1 {
		t.Fatal("erase")
	}
	real := must(c.Double(1.25))
	defer real.Close()
	if must(real.AsDouble()) != 1.25 {
		t.Fatal("real")
	}
	obj := must(c.New(Struct))
	defer obj.Close()
	flag := must(c.Bool(true))
	defer flag.Close()
	check(obj.Put("ok", flag))
	raw := must(c.Bytes([]byte{'a', 0, 'b'}))
	defer raw.Close()
	if string(must(raw.View())) != "a\x00b" {
		t.Fatal("bytes")
	}
	integer := must(c.Long(4))
	defer integer.Close()
	if _, err := obj.Bind("unknown"); err == nil {
		t.Fatal("unexpected method")
	}
	if _, err := obj.Invoke([]*Value{integer}, nil); err == nil {
		t.Fatal("unexpected invocation")
	}
	if _, err := c.Do("unknown", obj, nil); err == nil || c.LastError() == nil {
		t.Fatal("missing error")
	}
	diag := must(c.Diagnostic())
	defer diag.Close()
	if !strings.Contains(must(diag.Dump()), "code") {
		t.Fatal("diagnostic")
	}
	reply := must(c.Request(request))
	if !strings.Contains(reply, "go-1") || !strings.Contains(reply, "catalogue") {
		t.Fatal(reply)
	}
}
