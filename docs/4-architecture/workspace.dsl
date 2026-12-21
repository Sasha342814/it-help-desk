workspace "IT Help Desk" "Technical support tickets: submit, take, resolve." {

    model {
        employee = person "Employee" "Reports problems and follows their tickets"
        engineer = person "Support Engineer" "Takes tickets and resolves them"

        helpDesk = softwareSystem "IT Help Desk" "Tickets of the technical support of one organization" {
            webApp = container "Web App" "Pages for employees and support engineers" "HTML, JavaScript" "Browser"
            api = container "API" "Business rules and the REST API" "Python"
            database = container "Database" "Tickets, people, equipment, e-mails to send" "SQLite" "Database"
        }

        emailService = softwareSystem "E-mail Service" "Delivers the notifications" "External"

        employee -> webApp "Submits and follows tickets with"
        engineer -> webApp "Takes and resolves tickets with"
        webApp -> api "Sends requests to" "JSON/HTTP"
        api -> database "Reads and writes tickets in" "SQL"
        api -> emailService "Sends notifications through" "SMTP"
    }

    views {
        systemContext helpDesk "context" {
            include *
            autolayout tb
        }
        container helpDesk "containers" {
            include *
            autolayout tb
        }
        styles {
            element "Person" {
                shape Person
                background #08427b
                color #ffffff
            }
            element "Software System" {
                background #1168bd
                color #ffffff
            }
            element "External" {
                background #8a8a8a
                color #ffffff
            }
            element "Container" {
                background #438dd5
                color #ffffff
            }
            element "Database" {
                shape Cylinder
            }
            element "Browser" {
                shape WebBrowser
            }
        }
    }
}
