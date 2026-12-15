The question is whether a club may have a colour of its own. I looked at how the lists are drawn today, and two of my colleagues see it differently.

Cora (Customer): Members recognise their club by its name and its picture. A colour helps only where many clubs stand in one list, and most people are in two or three.

**Tilda (Tester):** A colour an owner picks freely will sooner or later be unreadable on the dark background. Someone has to decide what happens then.

| Way | Effort | Risk |
| --- | --- | --- |
| Free choice | small | unreadable text |
| Fixed palette | small | none |

1. The palette holds eight colours.
2. An owner can change the colour at any time.
3. Archived clubs are shown in grey.

```js
club.colour = palette[3]
```

I recommend the fixed palette. It gives up the exact brand colour some owners will ask for. Shall we go with eight fixed colours?

What has to hold, in this order:

1. The old picture stays visible.
2. **Diego (Developer):** The colour is stored with the club, not with the picture.
3. Nobody has to choose a colour.

- Existing clubs get a colour by themselves.

  Anders (Architect): Derive it from the name, so that nothing has to be stored for them.

  They can change it later.
- New clubs choose one.

The background is in [the guide][1].

[1]: https://example.com/guide
