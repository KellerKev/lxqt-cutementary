import QtQuick
import SddmComponents 2.0 as Sddm

Rectangle {
    id: root
    width: 1920
    height: 1080
    color: "#1b3060"

    readonly property string fontFamily: regular.status === FontLoader.Ready ? regular.name : "Ubuntu"
    readonly property color accent: config.accent || "#3689e6"
    readonly property bool onPrimary: typeof primaryScreen === "undefined" || primaryScreen
    property int userIndex: Math.max(0, userModel.lastIndex)
    property int sessionIndex: Math.max(0, sessionModel.lastIndex)
    readonly property var user: users.count > userIndex ? users.itemAt(userIndex) : null
    readonly property string login: user ? user.login : userModel.lastUser
    readonly property string displayName: user ? user.realName || user.login : userModel.lastUser

    function submit() {
        message.error = ""
        sddm.login(login, password.text, sessionIndex)
    }
    function selectUser(step) {
        userIndex = (userIndex + step + users.count) % users.count
        password.text = ""
        message.error = ""
        password.forceActiveFocus()
    }

    FontLoader { id: regular; source: "fonts/Inter-Regular.otf" }
    FontLoader { source: "fonts/Inter-SemiBold.otf" }
    FontLoader { source: "fonts/Inter-Light.otf" }
    Sddm.TextConstants { id: strings }

    // Read the C++ models through invisible items.
    Repeater {
        id: users
        model: userModel
        Item {
            readonly property string login: model.name
            readonly property string realName: model.realName
        }
    }
    Repeater {
        id: sessions
        model: sessionModel
        Item { readonly property string title: model.name }
    }

    Connections {
        target: sddm
        function onLoginFailed() {
            message.error = strings.loginFailed
            password.text = ""
            password.forceActiveFocus()
            shake.restart()
        }
    }

    Image {
        anchors.fill: parent
        source: config.background
        fillMode: Image.PreserveAspectCrop
    }
    Rectangle {
        anchors.fill: parent
        gradient: Gradient {
            GradientStop { position: 0; color: "#59101a38" }
            GradientStop { position: 0.5; color: "#33101a38" }
            GradientStop { position: 1; color: "#80101a38" }
        }
    }

    Item {
        anchors.fill: parent
        visible: root.onPrimary

        Column {
            anchors { horizontalCenter: parent.horizontalCenter; top: parent.top; topMargin: parent.height * 0.11 }
            spacing: 2
            Text {
                id: clock
                anchors.horizontalCenter: parent.horizontalCenter
                color: "white"
                font { family: root.fontFamily; pixelSize: 96; weight: Font.Light }
            }
            Text {
                id: date
                anchors.horizontalCenter: parent.horizontalCenter
                color: "#e6ffffff"
                font { family: root.fontFamily; pixelSize: 21 }
            }
            Timer {
                interval: 1000; running: true; repeat: true; triggeredOnStart: true
                onTriggered: {
                    const now = new Date()
                    clock.text = Qt.formatTime(now, "HH:mm")
                    date.text = now.toLocaleDateString(Qt.locale(), "dddd, d. MMMM")
                }
            }
        }

        Rectangle {
            id: card
            anchors.centerIn: parent
            anchors.verticalCenterOffset: parent.height * 0.09
            width: 380
            height: content.height + 68
            radius: 24
            color: "#2effffff"
            border { width: 1; color: "#40ffffff" }

            SequentialAnimation {
                id: shake
                NumberAnimation { target: card; property: "anchors.horizontalCenterOffset"; to: -12; duration: 50 }
                NumberAnimation { target: card; property: "anchors.horizontalCenterOffset"; to: 12; duration: 80 }
                NumberAnimation { target: card; property: "anchors.horizontalCenterOffset"; to: -6; duration: 70 }
                NumberAnimation { target: card; property: "anchors.horizontalCenterOffset"; to: 0; duration: 50 }
            }

            Column {
                id: content
                anchors.centerIn: parent
                width: parent.width - 64
                spacing: 18

                Item {
                    width: parent.width; height: 92
                    Rectangle {
                        anchors.centerIn: parent
                        width: 92; height: 92; radius: 46
                        gradient: Gradient {
                            GradientStop { position: 0; color: Qt.lighter(root.accent, 1.25) }
                            GradientStop { position: 1; color: Qt.darker(root.accent, 1.2) }
                        }
                        border { width: 2; color: "#99ffffff" }
                        Text {
                            anchors.centerIn: parent
                            text: root.displayName.charAt(0).toUpperCase()
                            color: "white"
                            font { family: root.fontFamily; pixelSize: 40; weight: Font.DemiBold }
                        }
                    }
                    IconButton {
                        anchors { left: parent.left; verticalCenter: parent.verticalCenter }
                        visible: users.count > 1
                        source: "arrow.svg"; rotation: 180
                        onClicked: root.selectUser(-1)
                    }
                    IconButton {
                        anchors { right: parent.right; verticalCenter: parent.verticalCenter }
                        visible: users.count > 1
                        source: "arrow.svg"
                        onClicked: root.selectUser(1)
                    }
                }

                Text {
                    width: parent.width
                    horizontalAlignment: Text.AlignHCenter
                    elide: Text.ElideRight
                    text: root.displayName
                    color: "white"
                    font { family: root.fontFamily; pixelSize: 22; weight: Font.DemiBold }
                }

                Rectangle {
                    width: parent.width; height: 48; radius: 24
                    color: "#f2ffffff"
                    border { width: password.activeFocus ? 2 : 0; color: root.accent }

                    TextInput {
                        id: password
                        anchors { left: parent.left; leftMargin: 20; right: go.left; rightMargin: 8; verticalCenter: parent.verticalCenter }
                        focus: true
                        clip: true
                        echoMode: TextInput.Password
                        passwordCharacter: "\u2022"
                        color: "#222831"
                        selectionColor: root.accent
                        font { family: root.fontFamily; pixelSize: 16 }
                        Accessible.name: strings.password
                        Keys.onReturnPressed: root.submit()
                        Keys.onEnterPressed: root.submit()

                        Text {
                            anchors.verticalCenter: parent.verticalCenter
                            visible: !password.text
                            text: strings.password
                            color: "#7a828e"
                            font: password.font
                        }
                    }
                    Rectangle {
                        id: go
                        anchors { right: parent.right; rightMargin: 6; verticalCenter: parent.verticalCenter }
                        width: 36; height: 36; radius: 18
                        color: goMouse.containsMouse ? Qt.lighter(root.accent, 1.12) : root.accent
                        Accessible.role: Accessible.Button
                        Accessible.name: strings.login
                        Image { anchors.centerIn: parent; width: 18; height: 18; sourceSize: Qt.size(36, 36); source: "arrow.svg" }
                        MouseArea {
                            id: goMouse
                            anchors.fill: parent
                            hoverEnabled: true
                            cursorShape: Qt.PointingHandCursor
                            onClicked: root.submit()
                        }
                    }
                }

                Text {
                    id: message
                    property string error
                    text: error || (keyboard.capsLock ? strings.capslockWarning : "")
                    width: parent.width
                    visible: text !== ""
                    horizontalAlignment: Text.AlignHCenter
                    wrapMode: Text.WordWrap
                    color: "white"
                    font { family: root.fontFamily; pixelSize: 14 }
                }
            }
        }

        // Session picker: click or press Space to go to the next one.
        Rectangle {
            id: picker
            anchors { left: parent.left; bottom: parent.bottom; margins: 32 }
            visible: sessions.count > 1
            width: sessionText.width + 36; height: 44; radius: 22
            color: sessionMouse.containsMouse || activeFocus ? "#40ffffff" : "#1effffff"
            activeFocusOnTab: visible
            function next() { root.sessionIndex = (root.sessionIndex + 1) % sessions.count }
            Keys.onSpacePressed: next()
            Text {
                id: sessionText
                anchors.centerIn: parent
                text: sessions.count > root.sessionIndex ? sessions.itemAt(root.sessionIndex).title : ""
                color: "white"
                font { family: root.fontFamily; pixelSize: 14 }
            }
            MouseArea {
                id: sessionMouse
                anchors.fill: parent
                hoverEnabled: true
                cursorShape: Qt.PointingHandCursor
                onClicked: picker.next()
            }
        }

        Row {
            anchors { right: parent.right; bottom: parent.bottom; margins: 32 }
            spacing: 12
            IconButton { source: "suspend.svg"; label: strings.suspend; visible: sddm.canSuspend; onClicked: sddm.suspend() }
            IconButton { source: "reboot.svg"; label: strings.reboot; visible: sddm.canReboot; onClicked: sddm.reboot() }
            IconButton { source: "shutdown.svg"; label: strings.shutdown; visible: sddm.canPowerOff; onClicked: sddm.powerOff() }
        }
    }

    Component.onCompleted: password.forceActiveFocus()
}
