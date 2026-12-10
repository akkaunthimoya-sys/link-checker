# Link Checker

Check HTTP(S) URLs listed one per line. Uses Python standard library only.

```sh
python check_links.py urls.txt --timeout 10
```

Exit code 1 indicates at least one invalid or failed URL. Some websites block automated requests or redirects; check failures manually.
