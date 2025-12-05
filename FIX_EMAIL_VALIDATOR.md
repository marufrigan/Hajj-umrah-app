# Fix: email-validator Missing

## The Error
```
ImportError: email-validator is not installed, run `pip install 'pydantic[email]'`
```

## Quick Fix

In your terminal (where you see the error), press `Ctrl + C` to stop the server, then run:

```bash
pip install email-validator
```

Or:

```bash
pip install 'pydantic[email]'
```

Then start the server again:

```bash
python3 run.py
```

## That's It!

After installing, the server should start successfully!

