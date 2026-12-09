// shippers — Northwind (6 rows). Data is embedded in this query, no external file needed.
// Dates are shifted +20 years (2016-2018) to match sql-practice.com.
let
    Source = Table.FromRows(
        Json.Document(Binary.Decompress(Binary.FromText("VY09C8IwFEX/Ssik0EC+njajoOLgUChOJUNoHjVYQmgd9N+btiJ2eMu5593bNFTQgtYJ0b/J6ZUGHMcMNsDVlgAAM6US1BYNlRnfYniiJ5VrH67DlaeEMbOnMj6jx8H1pL6HlELs1o3m26gzPvR9cLHFRcVhGhes5JxJKRnXsKgwjVf1L9yXMp+Rc7jL+Hi5/n0CA6WBWvsB", BinaryEncoding.Base64), Compression.Deflate)),
        type table [#"shipper_id" = nullable text, #"company_name" = nullable text, #"phone" = nullable text]
    ),
    #"Changed Type" = Table.TransformColumnTypes(Source, {{"shipper_id", Int64.Type}, {"company_name", type text}, {"phone", type text}}, "en-US")
in
    #"Changed Type"
