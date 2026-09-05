# Everything About `*args` and `**kwargs`

## The Core Idea
`*args` and `**kwargs` let a function accept **any number of arguments**—positional or keyword—without knowing in advance how many there will be.

* `*args` $\rightarrow$ collects extra positional arguments into a **tuple**
* `**kwargs` $\rightarrow$ collects extra keyword arguments into a **dict**

> 💡 **The Naming Convention**
> The names `args` and `kwargs` are just convention. The `*` and `**` are what actually matter, not the word itself. You could write `*vals` and `**opts` and it would work identically.
