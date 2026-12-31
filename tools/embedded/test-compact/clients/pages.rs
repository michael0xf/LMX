fn main() -> lmx::Result<()> {
    let c = lmx::Context::open()?;
    let doc = c.read("pages: 41\n")?;
    doc.put_long("pages", doc.get("pages")?.as_long()? + 1)?;
    let out = doc.dump()?;
    assert_eq!(out, "pages: 42");
    let err = c.request(concat!(
        "message:\n    id: \"rust\"\n    expression:\n",
        "        invoke:\n            method: \"tools/list\"\n",
    )).expect_err("Compact unexpectedly answered tools/list");
    assert_eq!(err.code, 12, "expected LMX_UNAVAILABLE, got {err}");
    println!("{out}");
    Ok(())
}
