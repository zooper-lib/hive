# 1. Send mail from the services

Accepted on 2026-02-10.

A service that has something to tell sends the mail itself, through the mail server, before it returns.

**Why:** One place less to look at, and the caller knows at once whether the mail went out.
