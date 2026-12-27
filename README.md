# Raqam (لغة رقم) - guide for people and coding agents

Raqam is Python 3 where letters are written as number codes. Semantics, keywords, builtins and libraries are exactly Python's. Source files end in `.rqm`. The reference implementation is `raqam.py`.

## How to write Raqam code (agents: follow this)
**Never type the codes by hand.** Write normal Python to `app.py`, then:

```
python raqam.py encode app.py > app.rqm
python raqam.py app.rqm          # run and verify
python raqam.py show app.rqm     # decode back to Python
```

To edit existing code: `show` it, edit the Python, `encode` again. Keep libraries to what the target has (the standalone binary has only the standard library).

## Rules
- Every code starts with `0`: lowercase `0..`, uppercase `#0..`, Arabic `$0..`.
- Digits are written between pipes: `|5|`, `|25|`, `|3.14|`.
- Spaces, indentation and symbols `( ) : = + - * / . , " '` stay as they are.
- `#` not followed by `0` starts a comment.
- Literal `#`, `$`, `|` are written `\#`, `\$`, `\|`.

## Lowercase
`01`=a `011`=b `0111`=c `01111`=d `02`=e `021`=f `0211`=g `02111`=h `021111`=i `022`=j `0221`=k `02211`=l `022111`=m `0221111`=n `0222`=o `02221`=p `022211`=q `0222111`=r `02221111`=s `02222`=t `03`=u `031`=v `0311`=w `03111`=x `031111`=y `032`=z

## Uppercase
`#01`=A `#011`=B `#0111`=C `#01111`=D `#02`=E `#021`=F `#0211`=G `#02111`=H `#021111`=I `#022`=J `#0221`=K `#02211`=L `#022111`=M `#0221111`=N `#0222`=O `#02221`=P `#022211`=Q `#0222111`=R `#02221111`=S `#02222`=T `#03`=U `#031`=V `#0311`=W `#03111`=X `#031111`=Y `#032`=Z

## Arabic
`$01`=ا `$011`=ب `$0111`=ت `$01111`=ث `$02`=ج `$021`=ح `$0211`=خ `$02111`=د `$021111`=ذ `$022`=ر `$0221`=ز `$02211`=س `$022111`=ش `$0221111`=ص `$0222`=ض `$02221`=ط `$022211`=ظ `$0222111`=ع `$02221111`=غ `$02222`=ف `$03`=ق `$031`=ك `$0311`=ل `$03111`=م `$031111`=ن `$032`=ه `$0321`=و `$03211`=ي `$032111`=ء `$0321111`=إ `$0322`=ؤ `$03221`=أ `$032211`=ة `$0322111`=ئ `$03221111`=ى
