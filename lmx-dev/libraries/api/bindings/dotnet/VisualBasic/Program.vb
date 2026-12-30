Option Strict On
Imports System.Globalization
Imports Lmx

Module Program
    Sub Main(args As String())
        Using c As New Context()
            Using doc = c.Read("count: 0" & vbLf)
                Using count = doc.Get("count")
                    doc.PutLong("count", count.AsLong() + 1)
                End Using
                If doc.Dumps().Trim() <> "count: 1" Then Throw New Exception("Unexpected document")
            End Using
            Dim limit As String = ""
            If args.Length > 0 Then
                Dim ms = Long.Parse(args(0), CultureInfo.InvariantCulture)
                limit = "    limit: " & ms.ToString(CultureInfo.InvariantCulture) & vbLf
            End If
            Dim reply = c.MessageText("message:" & vbLf & "    id: ""vb1""" & vbLf & limit &
                "    expression:" & vbLf & "        invoke:" & vbLf & "            method: ""tools/list""" & vbLf)
            If Not reply.Contains("vb1") OrElse Not reply.Contains("catalogue") Then Throw New Exception("Unexpected reply")
        End Using
        Console.WriteLine("PASS Visual Basic document and message")
    End Sub
End Module
