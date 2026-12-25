import QtQuick

// Round icon button with a caption shown on hover or keyboard focus.
Rectangle {
    id: button
    property alias source: image.source
    property string label
    signal clicked()

    width: 44; height: 44; radius: 22
    color: mouse.pressed ? "#66ffffff" : mouse.containsMouse || activeFocus ? "#40ffffff" : "#1effffff"
    border.width: activeFocus ? 2 : 0
    border.color: "#ccffffff"
    activeFocusOnTab: visible
    Behavior on color { ColorAnimation { duration: 120 } }

    Accessible.role: Accessible.Button
    Accessible.name: label
    Keys.onReturnPressed: clicked()
    Keys.onEnterPressed: clicked()
    Keys.onSpacePressed: clicked()

    Image {
        id: image
        anchors.centerIn: parent
        width: 20; height: 20
        sourceSize: Qt.size(40, 40)
    }
    Text {
        anchors { bottom: parent.top; bottomMargin: 8; horizontalCenter: parent.horizontalCenter }
        text: button.label
        visible: mouse.containsMouse || button.activeFocus
        color: "white"
        font { family: root.fontFamily; pixelSize: 13 }
    }
    MouseArea {
        id: mouse
        anchors.fill: parent
        hoverEnabled: true
        cursorShape: Qt.PointingHandCursor
        onClicked: button.clicked()
    }
}
