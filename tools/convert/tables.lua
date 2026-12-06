-- Render every pandoc table as a booktabs tabular (never a longtable, which
-- cannot live inside the book's boxes).  Columns with a relative width from
-- pandoc become ragged-right p-columns; otherwise columns follow the alignment.
local function cell_latex(cell)
  local doc = pandoc.Pandoc(cell.contents)
  local s = pandoc.write(doc, 'latex', {wrap_text = 'none'})
  s = s:gsub('^%s+', ''):gsub('%s+$', '')
  s = s:gsub('\n\n+', ' \\newline ')
  s = s:gsub('\n', ' ')
  return s
end

local function row_latex(row)
  local out = {}
  for _, c in ipairs(row.cells) do out[#out + 1] = cell_latex(c) end
  return table.concat(out, ' & ') .. ' \\\\'
end

function Table(tbl)
  local specs = {}
  local any_width = false
  for _, cs in ipairs(tbl.colspecs) do
    local w = cs[2]
    if type(w) == 'number' and w > 0 then any_width = true end
  end
  for _, cs in ipairs(tbl.colspecs) do
    local align, w = cs[1], cs[2]
    if any_width then
      if type(w) ~= 'number' or w <= 0 then w = 1 / #tbl.colspecs end
      specs[#specs + 1] = string.format(
        '>{\\raggedright\\arraybackslash}p{\\dimexpr %.3f\\linewidth-2\\tabcolsep\\relax}', w * 0.98)
    else
      local a = 'l'
      if align == 'AlignRight' then a = 'r' elseif align == 'AlignCenter' then a = 'c' end
      specs[#specs + 1] = a
    end
  end
  local lines = {}
  lines[#lines + 1] = '\\begin{center}\\small'
  lines[#lines + 1] = '\\begin{tabular}{@{}' .. table.concat(specs, '') .. '@{}}\\toprule'
  for _, r in ipairs(tbl.head.rows) do lines[#lines + 1] = row_latex(r) end
  if #tbl.head.rows > 0 then lines[#lines + 1] = '\\midrule' end
  for _, b in ipairs(tbl.bodies) do
    for _, r in ipairs(b.body) do lines[#lines + 1] = row_latex(r) end
  end
  lines[#lines + 1] = '\\bottomrule'
  lines[#lines + 1] = '\\end{tabular}'
  lines[#lines + 1] = '\\end{center}'
  return pandoc.RawBlock('latex', table.concat(lines, '\n'))
end
