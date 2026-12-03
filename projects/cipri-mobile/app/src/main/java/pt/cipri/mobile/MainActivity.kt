package pt.cipri.mobile

import android.os.Bundle
import androidx.activity.ComponentActivity
import androidx.activity.compose.setContent
import androidx.compose.foundation.layout.*
import androidx.compose.foundation.lazy.LazyColumn
import androidx.compose.foundation.lazy.items
import androidx.compose.material3.*
import androidx.compose.runtime.*
import androidx.compose.ui.Modifier
import androidx.compose.ui.unit.dp

private data class PortfolioItem(val name: String, val area: String, val detail: String)

class MainActivity : ComponentActivity() {
    override fun onCreate(savedInstanceState: Bundle?) {
        super.onCreate(savedInstanceState)
        setContent { MaterialTheme { PortfolioScreen() } }
    }
}

@OptIn(ExperimentalMaterial3Api::class)
@Composable
private fun PortfolioScreen() {
    val projects = listOf(
        PortfolioItem("AEROSYS", "Aerospace & Robotics", "6-DOF aircraft simulation and control research"),
        PortfolioItem("SENTINEL", "Cybersecurity", "Exposure analysis and risk prioritisation"),
        PortfolioItem("CLOUD", "Full-Stack", "REST APIs and distributed-system foundations"),
        PortfolioItem("INTELLIGENCE", "Machine Learning", "Reproducible model training and evaluation"),
        PortfolioItem("MOBILE", "Android Engineering", "Native Kotlin and Jetpack Compose application")
    )
    var selected by remember { mutableStateOf("AEROSYS") }
    Scaffold(topBar = { TopAppBar(title = { Text("CIPRI · Engineering Portfolio") }) }) { padding ->
        LazyColumn(contentPadding = padding, modifier = Modifier.fillMaxSize().padding(16.dp), verticalArrangement = Arrangement.spacedBy(12.dp)) {
            item { Text("Engineering, software and applied research", style = MaterialTheme.typography.titleMedium) }
            items(projects) { project ->
                ElevatedCard(onClick = { selected = project.name }, modifier = Modifier.fillMaxWidth()) {
                    Column(Modifier.padding(16.dp)) {
                        Text(project.name, style = MaterialTheme.typography.titleLarge)
                        Text(project.area, style = MaterialTheme.typography.labelLarge)
                        Text(project.detail)
                        if (selected == project.name) Text("Selected project", color = MaterialTheme.colorScheme.primary)
                    }
                }
            }
        }
    }
}
