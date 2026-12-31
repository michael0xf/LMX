Option Strict On
Imports System
Imports Lmx

Module Program
    Sub Main()
        Using c As New Context(), doc = c.Read("pages: 41" & vbLf)
            Using pages = doc.Get("pages")
                doc.PutLong("pages", pages.AsLong() + 1)
            End Using
            Dim output = doc.Dumps().Trim()
            If output <> "pages: 42" Then Throw New Exception(output)
            Try
                c.MessageText("message:" & vbLf & "    id: ""compact""" & vbLf &
                              "    expression:" & vbLf & "        invoke:" & vbLf &
                              "            method: ""tools/list""" & vbLf)
                Throw New Exception("Unexpected tools/list reply")
            Catch e As LmxException When e.Code = Status.Unavailable
            End Try
            Console.WriteLine(output)
        End Using
    End Sub
End Module
