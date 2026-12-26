-- \textcolor{name}{text} carries a class name: pandoc keeps it as an inline style.
function Span(el)
  local name = (el.attributes.style or ""):match("^color: *(%a+)")
  if name then
    return pandoc.Span(el.content, pandoc.Attr("", { name }))
  end
end
