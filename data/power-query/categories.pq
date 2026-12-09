// categories — Northwind (8 rows). Data is embedded in this query, no external file needed.
// Dates are shifted +20 years (2016-2018) to match sql-practice.com.
let
    Source = Table.FromRows(
        Json.Document(Binary.Decompress(Binary.FromText("NVBLa8MwDP4rIedA2XvnZtDTILBjyEGxP7emqR1kp6P/frKcXSzZ/l7SOLZPbdcecQfTGUn6n+hyY9mHa+oaE50DpMkgOWeApVCwDS2CnrqxfRZOH4P1N4SsAr9AVkyie+SHlM0UDcbi06V0aWWQ3ZWSSMfgw7nqvVQ9B5N9DEXwCymBc4kjeI9/nvrMqqTM14IlL44DR7sZTdNfJP8e9U3uJyYf0qGH8JYCOO5RDJO56ngrpUzVwyhMye+C/QblwxC3JfNDrgNjJYZtbvJeLT70ubijpGEvv443Xxcyg0JjNraK/SzLArkYbe1kIKs4J3tqp+kP", BinaryEncoding.Base64), Compression.Deflate)),
        type table [#"category_id" = nullable text, #"category_name" = nullable text, #"description" = nullable text]
    ),
    #"Changed Type" = Table.TransformColumnTypes(Source, {{"category_id", Int64.Type}, {"category_name", type text}, {"description", type text}}, "en-US")
in
    #"Changed Type"
